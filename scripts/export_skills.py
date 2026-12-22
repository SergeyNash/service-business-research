"""Export original ChatGPT skill folders into a new local directory."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, nargs="?", default=ROOT / ".research/export")
    target = parser.parse_args().destination.resolve()
    source = ROOT / "skills"
    if source == target or source in target.parents:
        parser.error("Choose a destination outside skills/")
    folders = sorted(p.parent for p in source.glob("*/SKILL.md"))
    if not folders:
        parser.error("No skills found")
    if target.exists():
        parser.error("Destination already exists. Choose a new directory.")
    target.mkdir(parents=True)
    for folder in folders:
        dest = target / folder.name
        alternate = folder / "SKILL.chatgpt.md"
        for path in folder.rglob("*"):
            if path.is_symlink() or not path.is_file() or path == alternate:
                continue
            output = dest / path.relative_to(folder)
            output.parent.mkdir(parents=True, exist_ok=True)
            original = alternate if path == folder / "SKILL.md" and alternate.is_file() and not alternate.is_symlink() else path
            shutil.copyfile(original, output)
    print(f"Exported {len(folders)} skills to {target}")


if __name__ == "__main__":
    main()
