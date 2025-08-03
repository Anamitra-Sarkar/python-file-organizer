# organizer.py
import os
import shutil

# --- CONFIGURATION ---
# The path to the folder you want to organize.
# IMPORTANT: Use a specific folder for testing, like a 'Downloads' or a custom 'Messy' folder.
# For this example, we'll organize the folder where the script itself is located.
# To target a different folder, change this path, e.g., "/home/anamitrasarkar/Downloads"
TARGET_FOLDER = "." # "." means the current directory

# This dictionary maps folder names to the file extensions they should contain.
# For example, all '.jpeg', '.jpg', '.png' files will be moved to the 'Images' folder.
FOLDER_MAPPINGS = {
    "Images": [".jpeg", ".jpg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Video": [".mp4", ".mov", ".avi", ".mkv"],
    "Scripts": [".py", ".js", ".sh", ".c", ".cpp"],
    # Any other file types will be moved to a generic 'Others' folder.
}

# --- SCRIPT LOGIC ---

def organize_folder(path):
    """
    Organizes files in a given path based on their extension.
    """
    print(f"Scanning folder: {os.path.abspath(path)}")

    # Get a list of all files in the target directory.
    # We use os.listdir() to get everything, then os.path.isfile() to filter out directories.
    files_in_dir = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

    # Loop through every file in the directory.
    for filename in files_in_dir:
        # Ignore this script itself and any hidden files.
        if filename == "organizer.py" or filename.startswith('.'):
            continue

        # Get the file extension (e.g., '.txt').
        file_extension = os.path.splitext(filename)[1].lower()

        # Find the destination folder for this file type.
        destination_folder = "Others" # Default folder
        for folder_name, extensions in FOLDER_MAPPINGS.items():
            if file_extension in extensions:
                destination_folder = folder_name
                break # Stop searching once a match is found

        # Create the destination folder if it doesn't exist.
        destination_path = os.path.join(path, destination_folder)
        if not os.path.exists(destination_path):
            os.makedirs(destination_path)
            print(f"Created folder: {destination_path}")

        # Construct the full source and destination paths.
        source_file_path = os.path.join(path, filename)
        destination_file_path = os.path.join(destination_path, filename)

        # Move the file.
        shutil.move(source_file_path, destination_file_path)
        print(f"Moved '{filename}' to '{destination_folder}'")

# --- EXECUTION ---
if __name__ == "__main__":
    organize_folder(TARGET_FOLDER)
    print("\n✅ Success! Folder organization is complete.")


