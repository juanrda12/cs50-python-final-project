# File Organizer - CS50P Final Project
#### Video Demo: https://youtu.be/tTpJfasF6cE
#### Description:
File Organizer is a Python command-line tool that automatically categorizes and organizes files by their extensions.
It features a safe simulation mode to preview changes and an execution mode that moves files into organized subfolders.
The project includes comprehensive unit tests and requires no external dependencies.

## Overview
File Organizer is a Python command-line tool that automatically organizes files in a directory by their file extensions. It scans a specified folder, categorizes files by their extensions, and can either simulate the organization process or actually move files into subfolders based on their types.

## Features
- **Safe Simulation Mode**: Preview what changes will be made without actually moving files
- **Actual Execution Mode**: Organize files by creating folders and moving files
- **File Categorization**: Groups files by their extensions (e.g., .txt, .jpg, .py)
- **Handles Special Cases**: Files without extensions are placed in a "no_extension" folder
- **Summary Report**: Provides a clear summary of files found and organized
- **Error Handling**: Validates directory existence and permissions

## Installation & Requirements
No external dependencies required! This project uses only Python's standard library.

```bash
# Clone or download the project
cd file_organizer

# The only requirement is Python 3.7+
# No pip install needed
```
## Usage
Run the program from the command line:

```bash
python project.py
```
### Follow the prompts:
- Enter the directory path you want to organize
- View the summary of files found

### Choose between:
- Simulation Mode (see what would happen)
- Execute Mode (actually organize files - requires confirmation)

### Exit (cancel operation)

## Project Structure
```bash
file_organizer/
├── project.py              # Main program with all functions
├── test_project.py         # Unit tests for key functions
├── requirements.txt        # No external dependencies
├── README.md               # This documentation
└── test_directory/         # Sample files for testing
    ├── document1.txt
    ├── photo1.jpg
    ├── script.py
    └── ... (other test files)
```

## Functions in project.py

**1. main()**

The entry point that orchestrates the entire process. Handles user input and coordinates all other functions.

**2. get_files_from_directory(directory_path: str) -> list[str]**

Lists all files (excluding directories) in the specified path. Includes error checking for non-existent directories and permission issues.

**3. categorize_files(file_list: list[str]) -> dict[str, list[str]]**

Groups files by their extensions. Files without extensions are categorized under "no_extension". Converts all extensions to lowercase for consistency.

**4. organize_files_simulation(directory_path: str, categorized_files: dict) -> None**

Displays what the program would do without making any changes. Shows which folders would be created and which files would be moved.

**5. organize_files_real(directory_path: str, categorized_files: dict) -> None**

Actually organizes files by creating subfolders and moving files. Requires explicit user confirmation.

**6. generate_summary(categorized_files: dict) -> str**

Generates a formatted summary showing how many files of each type were found.

## Testing
The project includes comprehensive unit tests using pytest:

* Run all tests
```bash
pytest test_project.py -v
```
**Expected output:**
```bash
test_get_files_from_directory PASSED
test_categorize_files PASSED
test_generate_summary PASSED
```

## Test Coverage
**test_get_files_from_directory():** Tests file listing with various scenarios.

**test_categorize_files():** Tests file categorization logic.

**test_generate_summary():** Tests summary generation format.

## Design Decisions

- **Safety First:** The program defaults to simulation mode to prevent accidental file movements.

- **Explicit Confirmation:** Execution mode requires typing "YES" to proceed.

- **Case Insensitive:** File extensions are converted to lowercase to avoid duplicates (e.g., .JPG and .jpg).

- **No External Dependencies:** Uses only Python's standard library for maximum portability.

- **Clear User Interface:** Provides step-by-step prompts and clear feedback.

## Example Usage

```bash
$ python project.py
============================================================
FILE ORGANIZER - CS50P Final Project
============================================================

Enter the directory path to organize: test_directory

Found 11 file(s) in 'test_directory'.

Summary of files found:
  - .txt: 2 files
  - .jpg: 1 file
  - .py: 2 files
  - ... etc

Total files: 11
```

## Future Enhancements
- Potential improvements could include:

- Recursive directory scanning

- Custom folder naming rules

- Undo functionality

- GUI interface

- Support for file content-based organization (not just extensions)

## License
This project was created as part of Harvard's CS50P course requirements.
