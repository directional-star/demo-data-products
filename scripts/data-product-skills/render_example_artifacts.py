"""Importable rendering logic for the Marketing Customer 360 example."""

from __future__ import annotations

from pathlib import Path

from _common import EXAMPLE_ROOT, collect_templates, fail, load_render_values, output_name_for_template, placeholders_in, repo_path, render_template_text


def render(values_path: Path, output_dir: Path, dry_run: bool, example_root: Path = EXAMPLE_ROOT) -> list[Path]:
    errors: list[str] = []
    values = load_render_values(values_path)
    templates = collect_templates(example_root)
    if not templates:
        fail(["no templates found to render"])

    rendered_paths: list[Path] = []
    for template_path in templates:
        text = template_path.read_text(encoding="utf-8")
        missing = [name for name in placeholders_in(text) if name not in values]
        if missing:
            errors.append(f"{repo_path(template_path)} missing render values: {', '.join(missing)}")
            continue
        rendered = render_template_text(text, values)
        unresolved = placeholders_in(rendered)
        if unresolved:
            errors.append(f"{repo_path(template_path)} left unresolved placeholders: {', '.join(unresolved)}")
            continue
        relative_parent = template_path.parent.relative_to(example_root / "templates")
        destination = output_dir / relative_parent / output_name_for_template(template_path)
        rendered_paths.append(destination)
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(rendered, encoding="utf-8")

    if errors:
        fail(errors)
    return rendered_paths


def render_example_artifacts(output_dir: Path, dry_run: bool = False) -> list[Path]:
    return render(EXAMPLE_ROOT / "artifacts" / "render-values.example.json", output_dir, dry_run, EXAMPLE_ROOT)
