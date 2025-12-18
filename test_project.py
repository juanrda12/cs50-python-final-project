"""
Unit tests for the file organizer project.
Run with: pytest test_project.py
"""

import os
import tempfile
from project import get_files_from_directory, categorize_files, generate_summary



def test_get_files_from_directory():
    """Test that get_files_from_directory returns correct file list."""

    # Create a temporary directory for testing
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create some test files
        open(os.path.join(tmpdir, "file1.txt"), "w").close()
        open(os.path.join(tmpdir, "file2.jpg"), "w").close()
        open(os.path.join(tmpdir, "file3.py"), "w").close()
        # Create a subdirectory (should not be included)
        os.mkdir(os.path.join(tmpdir, "subfolder"))

        # Get files from the temp directory
        files = get_files_from_directory(tmpdir)

        # Check that we got the right files
        assert len(files) == 3
        assert "file1.txt" in files
        assert "file2.jpg" in files
        assert "file3.py" in files
        assert "subfolder" not in files  # Directories should not be included

    # Test with non-existent directory
    files = get_files_from_directory("/non/existent/path")
    assert files == []  # Should return empty list

    print("✓ test_get_files_from_directory passed")



def test_categorize_files():
    """Test that categorize_files correctly groups files by extension."""

    # Test case 1: Normal files with extensions
    files1 = ["document.txt", "image.jpg", "data.txt", "photo.png"]
    result1 = categorize_files(files1)

    assert "txt" in result1
    assert len(result1["txt"]) == 2
    assert "document.txt" in result1["txt"]
    assert "image.jpg" in result1["jpg"]
    assert "photo.png" in result1["png"]

    # Test case 2: Files without extension
    files2 = ["README", "LICENSE", "script.py"]
    result2 = categorize_files(files2)

    assert "no_extension" in result2
    assert len(result2["no_extension"]) == 2
    assert "README" in result2["no_extension"]
    assert "script.py" in result2["py"]

    # Test case 3: Empty list
    result3 = categorize_files([])
    assert result3 == {}

    # Test case 4: Case sensitivity (should convert to lowercase)
    files4 = ["File.TXT", "file.txt", "IMAGE.JPG"]
    result4 = categorize_files(files4)

    assert "txt" in result4
    assert len(result4["txt"]) == 2
    assert "jpg" in result4

    print("✓ test_categorize_files passed")



def test_generate_summary():
    """Test that generate_summary returns correct formatted string."""
    # Test case 1: Normal files
    categorized1 = {
        "txt": ["file1.txt", "file2.txt"],
        "jpg": ["image.jpg"],
        "no_extension": ["README"]
    }

    result1 = generate_summary(categorized1)

    # Check key parts of the output
    assert "Summary of files found:" in result1
    assert ".txt: 2 files" in result1
    assert ".jpg: 1 file" in result1  # Singular 'file'
    assert "no extension: 1 file" in result1
    assert "Total files: 4" in result1

    # Test case 2: Empty dictionary
    result2 = generate_summary({})
    assert result2 == "No files to organize."

    # Test case 3: Single file type
    categorized3 = {"py": ["script.py"]}
    result3 = generate_summary(categorized3)
    assert ".py: 1 file" in result3
    assert "Total files: 1" in result3

    print("✓ test_generate_summary passed")
