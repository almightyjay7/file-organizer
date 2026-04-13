# Program Name: file_organizer.py
# Purpose: Organize files in a folder by moving them into folders based on file type.

import os
import shutil

def organize_files(folder):
    if not os.path.exists(folder):
        print("That folder does not exist.")
        return

    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        if os.path.isdir(file_path):
            continue

        if "." in filename:
            extension = filename.split(".")[-1].lower()
        else:
            extension = "no_extension"

        new_folder = os.path.join(folder, extension.upper() + "_Files")

        if not os.path.exists(new_folder):
            os.makedirs(new_folder)

        shutil.move(file_path, os.path.join(new_folder, filename))

    print("Files have been organized.")

def main():
    folder_name = input("Enter the folder name or path: ")
    organize_files(folder_name)

main()