# 📂 Task Automation with Python

## 📌 Overview

This project is a simple Python-based file organizer that automatically sorts files into different folders based on their file extensions. It helps keep directories clean and organized by moving files into categories such as Images, PDFs, Documents, Videos, Music, Python Files, and Others.

## ✨ Features

* Automatically organizes files by type.
* Creates folders if they do not already exist.
* Supports multiple file formats.
* Easy to use with any folder.
* Beginner-friendly Python project.

## 🛠 Technologies Used

* Python 3
* os module
* shutil module

## 📁 Supported File Types

| Category     | Extensions                                  |
| ------------ | ------------------------------------------- |
| Images       | .jpg, .jpeg, .png, .gif, .bmp, .webp        |
| PDFs         | .pdf                                        |
| Documents    | .doc, .docx, .txt, .ppt, .pptx, .xls, .xlsx |
| Videos       | .mp4, .mkv, .avi, .mov                      |
| Music        | .mp3, .wav                                  |
| Python Files | .py                                         |
| Others       | Any unsupported file type                   |

## ▶️ How to Run

1. Clone this repository.
2. Open the project in VS Code.
3. Run the following command:

```bash
python organizer.py
```

4. Enter the folder path you want to organize.
5. The program will automatically sort the files into appropriate folders.

## 📷 Example Output

```
Enter folder path:
C:\Users\User\Desktop\TestFolder

Moved: photo.jpg → Images
Moved: notes.pdf → PDFs
Moved: song.mp3 → Music

✅ Files organized successfully!
```

## 📚 What I Learned

* Working with files and folders using Python.
* Using the os module for file handling.
* Using the shutil module to move files.
* Automating repetitive tasks with Python.
* Writing clean and organized Python code.

## 👩‍💻 Author

Garima Patel
