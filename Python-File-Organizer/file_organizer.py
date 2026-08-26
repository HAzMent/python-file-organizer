from pathlib import Path
import shutil

# Folder containing the files we want to organize
SOURCE_FOLDER = Path(__file__).parent / "test_files"

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
}


def organize_files():
    if not SOURCE_FOLDER.exists():
        print("Error: test_files folder was not found.")
        return

    moved_files = 0

    for file in SOURCE_FOLDER.iterdir():
        if not file.is_file():
            continue

        extension = file.suffix.lower()

        for category, extensions in FILE_CATEGORIES.items():
            if extension in extensions:
                destination = SOURCE_FOLDER / category
                destination.mkdir(exist_ok=True)

                shutil.move(str(file), str(destination / file.name))

                print(f"Moved: {file.name} -> {category}")
                moved_files += 1
                break

    print(f"\nDone! Organized {moved_files} file(s).")


if __name__ == "__main__":
    organize_files()