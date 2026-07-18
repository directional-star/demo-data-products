"""Shared helpers for local-only data product example validators."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from string import Template
from typing import Dict, Iterable, List, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parents[2]
EXAMPLE_ROOT = REPO_ROOT / "examples" / "marketing-customer-360"
SCRIPTS_ROOT = REPO_ROOT / "scripts" / "data-product-skills"

MEDALLION_LAYERS = ("bronze", "silver", "gold")
EXPECTED_SKILL_PATHS = (
    ".cortex/skills/data-product/SKILL.md",
    ".cortex/skills/data-product/data-product-standards/SKILL.md",
    ".cortex/skills/data-product/data-product-grill-spec/SKILL.md",
    ".cortex/skills/data-product/data-product-openflow-ingest/SKILL.md",
    ".cortex/skills/data-product/data-product-dbt-model/SKILL.md",
    ".cortex/skills/data-product/data-product-quality-tests/SKILL.md",
    ".cortex/skills/data-product/data-product-orchestrate-tasks/SKILL.md",
    ".cortex/skills/data-product/data-product-semantic-view/SKILL.md",
    ".cortex/skills/data-product/data-product-observability/SKILL.md",
    ".cortex/skills/data-product/data-product-delivery-pr/SKILL.md",
)

TEXT_SUFFIXES = {
    ".md",
    ".sql",
    ".yml",
    ".yaml",
    ".template",
    ".json",
    ".py",
    ".txt",
}


SAFETY_PATTERNS = (
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}")),
    ("Snowflake account URL", re.compile(r"[a-z0-9_-]+\.[a-z0-9_-]+\.snowflakecomputing\.com", re.IGNORECASE)),
    ("HTTP URL", re.compile(r"https?://", re.IGNORECASE)),
    ("password assignment", re.compile(r"(?i)\b(password|secret|token|api[_-]?key)\s*[:=]\s*['\"]?(?!\$\{|<|PLACEHOLDER|placeholder|environment_or_secret_manager)[^'\"\s]+")),
)

PLACEHOLDER_PATTERN = re.compile(r"\$\{[A-Z0-9_]+\}")


def repo_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def fail(messages: Sequence[str]) -> None:
    for message in messages:
        print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def pass_message(message: str) -> None:
    print(f"OK: {message}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def iter_text_files(*roots: Path) -> Iterable[Path]:
    for root in roots:
        if not root.exists():
            continue
        for path in sorted(root.rglob("*")):
            if path.is_file() and path.suffix in TEXT_SUFFIXES:
                yield path


def parse_frontmatter(path: Path) -> Tuple[Dict[str, object], str]:
    text = read_text(path)
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end].strip().splitlines()
    data: Dict[str, object] = {}
    current_key = None
    for line in raw:
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            data.setdefault(current_key, [])
            value = line[4:].strip().strip('"\'')
            if isinstance(data[current_key], list):
                data[current_key].append(value)
            continue
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            current_key = key
            if value:
                data[key] = value.strip('"\'')
            else:
                data[key] = []
    return data, text[end + 5 :]


def placeholders_in(text: str) -> List[str]:
    return sorted(set(match.group(0)[2:-1] for match in PLACEHOLDER_PATTERN.finditer(text)))


def load_render_values(path: Path) -> Dict[str, str]:
    values = json.loads(read_text(path))
    if not isinstance(values, dict):
        raise ValueError(f"{repo_path(path)} must contain a JSON object")
    return {str(key): str(value) for key, value in values.items()}


def render_template_text(text: str, values: Dict[str, str]) -> str:
    return Template(text).safe_substitute(values)


def collect_templates(example_root: Path = EXAMPLE_ROOT) -> List[Path]:
    return sorted((example_root / "templates").rglob("*.template"))


def output_name_for_template(path: Path) -> str:
    name = path.name
    return name[: -len(".template")] if name.endswith(".template") else name
