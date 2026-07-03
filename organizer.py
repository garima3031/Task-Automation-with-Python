import os
import shutil

folder_path = input("Enter folder path: ")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "PDFs": [".pdf"],
    "Documents": [".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav"],
    "Python Files": [".py"],
    "Others": []
}

# Create folders if they don't exist
for folder in file_types:
    folder_location = os.path.join(folder_path, folder)
    if not os.path.exists(folder_location):
        os.makedirs(folder_location)

# Go through all files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get file extension
    extension = os.path.splitext(file)[1].lower()

    moved = False

    # Check category
    for folder, extensions in file_types.items():
        if extension in extensions:
            shutil.move(file_path, os.path.join(folder_path, folder, file))
            print(f"Moved: {file} → {folder}")
            moved = True
            break

    # Move unknown files to Others
    if not moved:
        shutil.move(file_path, os.path.join(folder_path, "Others", file))
        print(f"Moved: {file} → Others")

print("\n✅ Files organized successfully!")