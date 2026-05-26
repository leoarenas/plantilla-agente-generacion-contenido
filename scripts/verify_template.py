from __future__ import annotations

import argparse
from pathlib import Path


REQUIRED_PATHS = [
    "skills/content-engine/SKILL.md",
    "skills/content-engine/agents/openai.yaml",
    "skills/content-engine/scripts/bootstrap_content_engine.py",
    "skills/content-engine/scripts/new_run.py",
    "skills/content-engine/scripts/publish_upload_post.py",
    "content-engine-runtime/briefs/brand-brief.yaml",
    "content-engine-runtime/briefs/brand-brief-formulario-es.yaml",
    "content-engine-runtime/config/.env.example",
    "content-engine-runtime/config/.env",
    "content-engine-runtime/templates/content-request.md",
    "content-engine-runtime/publish/publish-request.json",
]


LEGACY_PATHS = [
    "resumen-contexto-codex-m-electricidad.docx",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify that the content-engine template is ready to use on a new machine."
    )
    parser.add_argument(
        "--workspace",
        default=".",
        help="Repo root or workspace root.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    workspace_root = Path(args.workspace).resolve()
    missing = [path for path in REQUIRED_PATHS if not (workspace_root / path).exists()]
    legacy = [path for path in LEGACY_PATHS if (workspace_root / path).exists()]

    if missing:
        print("Missing required paths:")
        for path in missing:
            print(f"- {path}")
        return 1

    if legacy:
        print("Legacy files should be removed before sharing this template:")
        for path in legacy:
            print(f"- {path}")
        return 1

    print("Template verification OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
