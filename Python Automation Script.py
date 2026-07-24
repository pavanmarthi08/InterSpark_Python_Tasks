import os
import shutil
from datetime import datetime

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav",".m4a"],
}

LOG_FILE = "file_log.txt"


def write_log(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")


def organize(folder):
    try:

        if not os.path.exists(folder):
            print("Folder does not exist.")
            return

        for category in FILE_TYPES:
            os.makedirs(os.path.join(folder, category), exist_ok=True)

        other_folder = os.path.join(folder, "Others")
        os.makedirs(other_folder, exist_ok=True)

        for file in os.listdir(folder):

            file_path = os.path.join(folder, file)

            if os.path.isdir(file_path):
                continue

            extension = os.path.splitext(file)[1].lower()

            moved = False

            for category, extensions in FILE_TYPES.items():

                if extension in extensions:

                    destination = os.path.join(folder, category, file)

                    shutil.move(file_path, destination)

                    print(f"Moved {file} -> {category}")

                    write_log(f"Moved {file} to {category}")

                    moved = True
                    break

            if not moved:
                destination = os.path.join(other_folder, file)
                shutil.move(file_path, destination)
                print(f"Moved {file} -> Others")
                write_log(f"Moved {file} to Others")

        print("\nOrganization Completed Successfully!")

    except PermissionError:
        print("Permission denied.")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)
        write_log(str(e))


folder = input("Enter folder path: ")
organize(folder)