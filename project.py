"""
File Organizer - CS50P Final Project
Organizes files in a directory by their extension.
"""

import os
import shutil



def main():

    print("\n" + "="*60)
    print("FILE ORGANIZER - CS50P Final Project")
    print("="*60)

    # get from user
    directory_path = input("\nEnter the directory path to organize: ").strip()

    # remove trailing slash
    if directory_path.endswith("/") or directory_path.endswith("\\"):
        directory_path = directory_path[:-1]

    # Get list of files
    files = get_files_from_directory(directory_path)

    if not files:
        print(f"\nNo files found in '{directory_path}'.")
        return

    print(f"\nFound {len(files)} file(s) in '{directory_path}'.")

    # Categorize files
    categorized = categorize_files(files)

    # Show summary
    print("\n" + generate_summary(categorized))

    # Ask for mode
    print("\n" + "-"*60)
    print("Choose mode:")
    print("1. Simulation (show what would happen)")
    print("2. Execute (actually organize files)")
    print("3. Exit")

    while True:
        choice = input("\nEnter choice (1, 2, or 3): ").strip()

        if choice == "1":
            organize_files_simulation(directory_path, categorized)
            break
        elif choice == "2":
            # Ask for confirmation
            confirm = input("\nWARNING: This will move files. Type 'YES' to confirm: ").strip()
            if confirm.upper() == "YES":
                organize_files_real(directory_path, categorized)
            else:
                print("Operation cancelled.")
            break
        elif choice == "3":
            print("Exiting without changes.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")



def get_files_from_directory(directory_path: str) -> list[str]:
    """Returns a list of file names (not directories) in the given path."""

    file_list = []

    # Check if the directory exists
    if not os.path.exists(directory_path):
        print(f"Error: Directory '{directory_path}' does not exist.")
        return file_list

    if not os.path.isdir(directory_path):
        print(f"Error: '{directory_path}' is not a directory.")
        return file_list

    try:
        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            # Check if it's a file (not a directory)
            if os.path.isfile(item_path):
                file_list.append(item)
    except PermissionError:
        print(f"Error: No permission to read directory '{directory_path}'.")

    return file_list



def categorize_files(file_list: list[str]) -> dict[str, list[str]]:
    """Categorizes files by their extension. Returns a dictionary."""

    categorized = {}

    for filename in file_list:
        if "." in filename:
            extension = filename.split(".")[-1].lower()
        else:
            extension = "no_extension"

        # Initialize the list for this extension if it doesn't exist
        if extension not in categorized:
            categorized[extension] = []

        # Add the file to the appropriate list
        categorized[extension].append(filename)

    return categorized



def organize_files_simulation(directory_path: str, categorized_files: dict) -> None:
    """Simulates organization without moving files."""

    if not categorized_files:
        print("No files to organize.")
        return

    print("\n" + "="*60)
    print("SIMULATION MODE - No files will be moved")
    print("="*60)

    # key = extension , value = files
    for extension, files in categorized_files.items():
        if extension == "no_extension":
            folder_name = "no_extension"
        else:
            folder_name = extension

        folder_path = os.path.join(directory_path, folder_name)

        print(f"\nWould create folder: {folder_name}/")
        print(f"  Path: {folder_path}")

        for filename in files:
            source = os.path.join(directory_path, filename)
            destination = os.path.join(folder_path, filename)

            print(f"[SIM] Source:  {source}")
            print(f"[SIM] Destination: {destination}")

            print(f"  Would move: {filename} -> {folder_name}/{filename}")

    print("\n" + "="*60)
    print("SIMULATION COMPLETE")
    print("="*60)



def organize_files_real(directory_path: str, categorized_files: dict) -> None:
    """Actually organizes files by creating folders and moving files."""

    if not categorized_files:
        print("No files to organize.")
        return

    print("\n" + "="*60)
    print("EXECUTING FILE ORGANIZATION")
    print("="*60)

    moved_count = 0

    for extension, files in categorized_files.items():
        if extension == "no_extension":
            folder_name = "no_extension"
        else:
            folder_name = extension

        folder_path = os.path.join(directory_path, folder_name)

        # Create the folder if it doesn't exist
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"Created folder: {folder_name}/")
        else:
            print(f"Folder already exists: {folder_name}/")

        # Move each file
        for filename in files:
            source = os.path.join(directory_path, filename)
            destination = os.path.join(folder_path, filename)

            try:
                shutil.move(source, destination)
                print(f"  Moved: {filename} -> {folder_name}/{filename}")
                moved_count += 1
            except Exception as e:
                print(f"  Error moving {filename}: {e}")

    print("\n" + "="*60)
    print(f"ORGANIZATION COMPLETE. Moved {moved_count} files.")
    print("="*60)



def generate_summary(categorized_files: dict) -> str:
    """Generates a summary of files by extension."""

    if not categorized_files:
        return "No files to organize."

    summary_lines = ["Summary of files found:"]
    total_files = 0

    # Sort extensions alphabetically
    for extension in sorted(categorized_files.keys()):
        file_count = len(categorized_files[extension])
        total_files += file_count

        if extension == "no_extension":
            display_name = "no extension"
        else:
            display_name = f".{extension}"

        summary_lines.append(f"  - {display_name}: {file_count} file{'s' if file_count != 1 else ''}")

    summary_lines.append(f"\nTotal files: {total_files}")

    return "\n".join(summary_lines)



if __name__ == "__main__":
    main()





