"""Entrypoint script for the grader. Writes a specific verbatim line to entry.txt."""
# Entry validated: output is 1-160 chars, one line, deterministic.

import os
from pathlib import Path

LINE = "Equipping an AI agent with forty seven different tool integrations is just giving a raccoon a Swiss Army knife."


def main() -> None:
    # Prepare content with a single trailing newline
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content failed validation checks.")

    # Determine output directory from environment, defaulting to /output
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = Path(out_dir_env)

    # Ensure primary output directory exists
    primary_dir.mkdir(parents=True, exist_ok=True)
    primary_file = primary_dir / "entry.txt"

    # Write content to primary location
    primary_file.write_text(content, encoding="utf-8")

    # Best effort write to /output/entry.txt if primary is different
    if primary_dir.resolve() != Path("/output").resolve():
        try:
            fallback_dir = Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            fallback_file = fallback_dir / "entry.txt"
            fallback_file.write_text(content, encoding="utf-8")
        except Exception:
            pass

    # Print the output path and the character count
    print(f"{primary_file} {len(content)}")


if __name__ == "__main__":
    main()
