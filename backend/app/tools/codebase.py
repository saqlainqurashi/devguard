
from pathlib import Path

from app.config import settings


IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
}

ALLOWED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".json",
    ".toml",
    ".yaml",
    ".yml",
    ".md",
    ".txt",
}

BLOCKED_FILES = {
    ".env",
    ".env.local",
    ".env.production",
    "id_rsa",
}

MAX_FILES = 50
MAX_FILE_SIZE = 50_000
MAX_TOTAL_SIZE = 500_000


def inspect_repository() -> dict:

    root = Path(settings.WORKSPACE_ROOT).resolve()

    if not root.exists() or not root.is_dir():
        raise ValueError("Invalid workspace directory")

    files = []
    total_size = 0

    for path in root.rglob("*"):

        if any(part in IGNORED_DIRS for part in path.parts):
            continue

        if not path.is_file():
            continue

        if path.name in BLOCKED_FILES:
            continue

        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        resolved_path = path.resolve()

        if not resolved_path.is_relative_to(root):
            continue

        if path.stat().st_size > MAX_FILE_SIZE:
            continue

        if len(files) >= MAX_FILES:
            break

        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        if total_size + len(content.encode("utf-8")) > MAX_TOTAL_SIZE:
            break

        relative_path = resolved_path.relative_to(root)

        files.append({
            "path": str(relative_path),
            "content": content
        })

        total_size += len(content.encode("utf-8"))

    return {
        "repository": root.name,
        "total_files": len(files),
        "files": files
    }
