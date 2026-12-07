"""Build the installable skill without copying repository or run artifacts."""

import argparse
from io import BytesIO
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "octfis-functional-qa"


def build_archive(root: Path, destination: Path) -> None:
    root = root.resolve()
    entries = (root / "tools" / "skill-files.txt").read_text(encoding="utf-8").splitlines()
    if "SKILL.md" not in entries or len(set(entries)) != len(entries):
        raise ValueError("The skill manifest must contain SKILL.md and distinct file paths.")
    payload = BytesIO()
    with ZipFile(payload, "w") as archive:
        for entry in sorted(entries):
            relative = PurePosixPath(entry)
            if (not relative.parts or relative.is_absolute() or relative.as_posix() != entry
                    or ".." in relative.parts or "\\" in entry or ":" in entry):
                raise ValueError(f"Invalid package path: {entry!r}")
            source = root.joinpath(*relative.parts)
            if not source.is_file() or source.resolve() != source:
                raise ValueError(f"Missing, linked, or invalid package file: {entry}")
            contents = source.read_bytes().replace(b"\r\n", b"\n")
            # Store plain text with fixed ZIP metadata for identical output across hosts.
            member = ZipInfo(f"{SKILL_NAME}/{entry}", date_time=(1980, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, contents)

    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("xb") as output:
        output.write(payload.getbuffer())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="path to a new .zip file")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".zip":
        parser.error("output path must end in .zip")
    try:
        build_archive(ROOT, args.output)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Unable to build skill ZIP: {exc}\n")
    print(f"Created {args.output}")


if __name__ == "__main__":
    main()
