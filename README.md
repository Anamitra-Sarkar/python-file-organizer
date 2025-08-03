Automatic File Organizer
This is a Python script that automatically organizes files in a specified directory by moving them into subfolders based on their file type. It's a practical tool for cleaning up messy folders like "Downloads" and keeping your files tidy.

The Problem
Folders like "Downloads" often become cluttered with a mix of images, documents, installers, archives, and other files. Finding a specific file in this mess can be difficult and time-consuming. This script solves the problem by automating the sorting process.

Features
Automatic Sorting: Scans a target folder and sorts files into categorized subfolders.

Customizable Categories: Easily configure which file extensions belong to which folder (e.g., 'Images', 'Documents', 'Archives').

Smart Folder Creation: Automatically creates the necessary category folders if they don't already exist.

Safe to Run: The script is designed to ignore itself and any hidden system files, ensuring it only organizes the intended files.

Extensible: New file types and categories can be added by simply updating the FOLDER_MAPPINGS dictionary in the script.

Technologies Used
Python: The core programming language for the script.

os: A Python standard library used to interact with the operating system, such as listing files and creating directories.

shutil: A Python standard library used for high-level file operations, like moving files.

How to Run the Script
Prerequisites: This script uses Python's built-in libraries, so you only need Python 3 installed.

Configuration (Optional):

Open the organizer.py file in a text editor.

To organize a specific folder, change the TARGET_FOLDER variable to the desired path (e.g., TARGET_FOLDER = "/home/your_username/Downloads"). By default, it organizes the folder it's currently in.

Run the Organizer:

Place the organizer.py script inside the folder you wish to organize (or configure the TARGET_FOLDER path).

Open your terminal, navigate to that directory, and execute the script:

python3 organizer.py

Output: The script will print the actions it's taking (creating folders, moving files). Once complete, your files will be neatly sorted into subfolders like Images, Documents, Archives, etc.
