"""`curate`: add a module folder, from scratch or pulled from a registry."""

import json
import re
import tempfile
import urllib.request
from pathlib import Path

import typer
import yaml
from just_dna_compiler.compiler import reverse_module

app = typer.Typer(no_args_is_help=True, add_completion=False)

DEFAULT_REGISTRY = "https://module-polygon.just-dna.life"
NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")

REQUIREMENTS_TEMPLATE = """\
# {title}: requirements

The person's document. The curator reads it whole before the first row and never settles what it
leaves open; that goes to the person.

## What the module reports

<!-- The trait or condition, for whom, and what a reader learns from a result. -->

## Seed list

<!-- Where the variants come from: the module's current spec, an anchor GWAS, a panel. -->

## What counts as evidence

<!-- Which study designs set which tier; what replication means here; what drops a row. -->

## Decisions left to the module's author

<!-- Open questions, numbered, each answered here once the person decides. -->
"""

PROGRESS_TEMPLATE = """\
# {title}: curation progress

The curator's order of work for this module, and why that order.

## Next

## Done
"""


def _module_dir(root: Path, name: str) -> Path:
    if not NAME_PATTERN.match(name):
        raise typer.BadParameter(f"{name!r}: a module name is lower case letters, digits and underscores")
    target = root / "modules" / name
    if target.exists():
        raise typer.BadParameter(f"{target} already exists; a module is added once")
    return target


def _write_templates(target: Path, title: str) -> None:
    (target / "rows").mkdir(parents=True, exist_ok=True)
    (target / "rows" / ".gitkeep").touch()
    (target / "REQUIREMENTS.md").write_text(REQUIREMENTS_TEMPLATE.format(title=title))
    (target / "PROGRESS.md").write_text(PROGRESS_TEMPLATE.format(title=title))


def new_module_folder(root: Path, name: str, title: str, description: str) -> Path:
    """Create modules/<name>/ with an empty spec, templates and rows/."""
    target = _module_dir(root, name)
    spec_dir = target / "spec"
    spec_dir.mkdir(parents=True)
    spec = {
        "schema_version": "1.0",
        "module": {"name": name, "title": title, "description": description, "version": "0.1.0"},
        "genome_build": "GRCh38",
    }
    (spec_dir / "module_spec.yaml").write_text(yaml.safe_dump(spec, sort_keys=False))
    _write_templates(target, title)
    return target


def _get(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def pull_module_folder(root: Path, namespace: str, name: str, version: str | None, registry: str) -> Path:
    """Download a published module's artifact and reverse it into modules/<name>/spec/."""
    target = _module_dir(root, name)
    base = f"{registry.rstrip('/')}/api/v1/modules/{namespace}/{name}"
    if version is None:
        version = json.loads(_get(base))["latest_version"]
    listing = json.loads(_get(f"{base}/versions/{version}/download"))
    manifest = json.loads(_get(f"{base}/versions/{version}/manifest"))
    extras = [manifest.get("readme"), manifest.get("logo")]
    with tempfile.TemporaryDirectory() as tmp:
        artifact = Path(tmp)
        for entry in listing["files"]:
            (artifact / entry["name"]).write_bytes(_get(f"{registry.rstrip('/')}{entry['url']}"))
        for extra in extras:
            file_name = extra.get("name") if isinstance(extra, dict) else extra
            if file_name:
                (artifact / file_name).write_bytes(_get(f"{base}/versions/{version}/files/{file_name}"))
        (artifact / "manifest.json").write_text(json.dumps(manifest))
        reverse_module(artifact, target / "spec")
    title = manifest.get("display", {}).get("title") or name
    _write_templates(target, title)
    return target


@app.command("new-module")
def new_module(
    name: str,
    title: str = typer.Option(..., help="The module's display title."),
    description: str = typer.Option("", help="One line on what it reports."),
    root: Path = typer.Option(Path("."), help="The repository root."),
) -> None:
    """Create an empty module folder."""
    typer.echo(new_module_folder(root, name, title, description))


@app.command("pull")
def pull(
    module: str = typer.Argument(..., help="namespace/name"),
    version: str | None = typer.Option(None, help="Defaults to the latest version."),
    registry: str = typer.Option(DEFAULT_REGISTRY, help="The registry's base URL."),
    root: Path = typer.Option(Path("."), help="The repository root."),
) -> None:
    """Bring a published module in as its editable spec."""
    namespace, _, name = module.partition("/")
    if not name:
        raise typer.BadParameter("give the module as namespace/name")
    typer.echo(pull_module_folder(root, namespace, name, version, registry))
