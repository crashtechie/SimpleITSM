from __future__ import annotations

import argparse
import secrets
from pathlib import Path


SECRET_KEY_NAME = "SECRET_KEY"
DB_PASSWORD_NAME = "DB_PASSWORD"


def generate_secret(length: int = 50) -> str:
    return secrets.token_urlsafe(length)


def load_env_lines(env_path: Path) -> list[str]:
    if not env_path.exists():
        return []
    return env_path.read_text(encoding="utf-8").splitlines()


def update_env_lines(lines: list[str], updates: dict[str, str]) -> list[str]:
    updated_lines: list[str] = []
    seen_keys: set[str] = set()

    for raw_line in lines:
        stripped = raw_line.lstrip()
        if not stripped or stripped.startswith("#") or "=" not in raw_line:
            updated_lines.append(raw_line)
            continue

        key, _ = raw_line.split("=", 1)
        normalized_key = key.strip()
        if normalized_key in updates:
            updated_lines.append(f"{normalized_key}={updates[normalized_key]}")
            seen_keys.add(normalized_key)
        else:
            updated_lines.append(raw_line)

    for key, value in updates.items():
        if key not in seen_keys:
            updated_lines.append(f"{key}={value}")

    return updated_lines


def write_env_file(env_path: Path, updates: dict[str, str]) -> None:
    lines = load_env_lines(env_path)
    updated_lines = update_env_lines(lines, updates)
    env_path.write_text("\n".join(updated_lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate new Django and database passwords and write them to backend/.env."
    )
    parser.add_argument(
        "--env-file",
        type=Path,
        default=Path(__file__).resolve().parents[1] / ".env",
        help="Path to the .env file to update.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    env_path: Path = args.env_file

    updates = {
        SECRET_KEY_NAME: generate_secret(50),
        DB_PASSWORD_NAME: generate_secret(32),
    }

    write_env_file(env_path, updates)
    print(f"Updated {SECRET_KEY_NAME} and {DB_PASSWORD_NAME} in {env_path.name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())