
"""
SMART FILE ORGANIZER
Datheon Python Programming Internship
Run: python organizer.py
"""

import logging
import shutil
from pathlib import Path

# Log file will be created beside this Python file
LOG_FILE = Path(__file__).resolve().parent / "organizer.log"

# Configure logging only when the program runs
def setup_logging():
    try:
        logging.basicConfig(
            filename=str(LOG_FILE),
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s",
            force=True
        )
    except OSError as error:
        print(f"Warning: Logging is unavailable: {error}")


# File categories
CATEGORIES = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".rtf": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",
    ".webp": "Images",

    # Videos
    ".mp4": "Videos",
    ".mov": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",

    # Code
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".json": "Code",
}


def unique_destination(folder, filename):
    """Prevent overwriting files with the same name."""

    destination = folder / filename

    if not destination.exists():
        return destination

    stem = Path(filename).stem
    suffix = Path(filename).suffix
    counter = 1

    while True:
        new_name = f"{stem} ({counter}){suffix}"
        destination = folder / new_name

        if not destination.exists():
            return destination

        counter += 1


def organize_directory(target, dry_run=True):
    """Preview or organize files inside the selected folder."""

    target = Path(target).expanduser().resolve()

    if not target.exists() or not target.is_dir():
        raise ValueError("The selected path is not a valid folder.")

    moved = []
    skipped = []
    errors = []

    for item in target.iterdir():

        # Ignore folders
        if not item.is_file():
            continue

        category = CATEGORIES.get(item.suffix.lower())

        # Skip unsupported files
        if category is None:
            skipped.append(item.name)
            continue

        folder = target / category
        destination = unique_destination(folder, item.name)

        # Preview only
        if dry_run:
            moved.append((
                item.name,
                str(destination.relative_to(target)),
                "PREVIEW"
            ))
            continue

        try:
            folder.mkdir(parents=True, exist_ok=True)

            destination = unique_destination(folder, item.name)

            shutil.move(str(item), str(destination))

            moved.append((
                item.name,
                str(destination.relative_to(target)),
                "MOVED"
            ))

            logging.info(
                "Moved %s to %s",
                item.name,
                destination
            )

        except PermissionError:
            errors.append((item.name, "Permission denied"))
            logging.exception("Permission denied: %s", item)

        except OSError as error:
            errors.append((item.name, str(error)))
            logging.exception("Could not move: %s", item)

    return moved, skipped, errors


def main():

    setup_logging()

    print("\n" + "=" * 60)
    print("                 SMART FILE ORGANIZER")
    print("=" * 60)

    print("\nOrganize your files automatically!")
    print("Files will be previewed before moving.")
    print("Nothing moves without your confirmation.")

    raw_path = input(
        "\nEnter folder path to organize: "
    ).strip().strip('"')

    try:
        preview, skipped, errors = organize_directory(
            raw_path,
            dry_run=True
        )

    except (ValueError, OSError) as error:
        print(f"\nError: {error}")
        return

    # Display preview
    print("\n" + "-" * 60)
    print("                    FILE PREVIEW")
    print("-" * 60)

    if preview:
        for name, destination, status in preview:
            print(f"{name:<25} -> {destination}")
    else:
        print("No supported files found.")

    print("\nSupported files:", len(preview))
    print("Unsupported files:", len(skipped))

    # Ask permission before moving
    confirm = input(
        "\nDo you want to move these files? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("\nOperation cancelled. No files were moved.")
        return

    # Organize files
    moved, skipped, errors = organize_directory(
        raw_path,
        dry_run=False
    )

    # Final report
    print("\n" + "=" * 60)
    print("                ORGANIZATION REPORT")
    print("=" * 60)

    print(f"\nFiles moved: {len(moved)}")
    print(f"Files skipped: {len(skipped)}")
    print(f"Errors: {len(errors)}")

    if errors:
        print("\nERROR DETAILS:")

        for name, reason in errors:
            print(f"{name}: {reason}")

    print("\nActivity log:", LOG_FILE)
    print("\nFile organization completed successfully!")


if __name__ == "__main__":
    main()
