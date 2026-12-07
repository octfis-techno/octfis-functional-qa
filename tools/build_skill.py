"""Build the installable skill without copying repository or run artifacts."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "octfis-functional-qa"
PACKAGE_TYPES = {
    "assets": {".md"},
    "references": {".md"},
    "scripts": {".py"},
}


def build_archive(root: Path, destination: Path) -> None:
    files = [root / "SKILL.md"]
    for directory, suffixes in PACKAGE_TYPES.items():
        package_directory = root / directory
        if not package_directory.is_dir() or package_directory.is_symlink():
            raise ValueError(f"Missing or invalid package directory: {directory}")
        files.extend(
            path for path in sorted(package_directory.iterdir())
            if not path.name.startswith(".") and path.suffix in suffixes
        )

    contents = {}
    for path in files:
        if not path.is_file() or path.is_symlink():
            raise ValueError(f"Missing or invalid package file: {path.relative_to(root)}")
        member = path.relative_to(root).as_posix()
        contents[f"{SKILL_NAME}/{member}"] = path.read_bytes()

    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "x", compression=ZIP_DEFLATED) as archive:
        for member, content in contents.items():
            archive.writestr(member, content)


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
