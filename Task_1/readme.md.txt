# 📂 Python File Organizer Automation Script

## 📖 Overview

The **Python File Organizer Automation Script** is a simple automation tool developed using Python. It organizes files into separate folders based on their file extensions, making directories clean and easy to manage.

This project was completed as **Task 1** of the **InternSpark Python Internship**.

---

## 🎯 Objective

Develop a Python automation script that performs file operations such as organizing files into categories, supports user input, generates operation logs, and handles exceptions gracefully.

---

## ✨ Features

- 📁 Automatically categorizes files into:
  - Images
  - Documents
  - Videos
  - Audio
  - Others
- 📂 Creates category folders automatically if they don't exist.
- 📝 Generates a **file_log.txt** containing all file operations.
- ⚠️ Uses exception handling to manage runtime errors.
- 👤 Accepts the folder path from the user.
- 📊 Displays the total number of files processed.
- 🚫 Skips folders and the generated log file during organization.

---

## 🛠 Technologies Used

- Python 3
- `os` Module
- `shutil` Module
- `datetime` Module

---

## 📁 Supported File Types

| Category | Extensions |
|----------|------------|
| Images | .jpg, .jpeg, .png, .gif |
| Documents | .pdf, .doc, .docx, .txt, .ppt, .pptx |
| Videos | .mp4, .mkv, .avi |
| Audio | .mp3, .wav, .m4a |
| Others | Any unsupported file type |

---

## 📂 Project Structure

```
Task-1-Python-Automation-Script/
│
├── organizer.py
├── README.md
├── screenshots/
│   ├── before.png
│   ├── output.png
│   ├── after.png
│   └── log_file.png
└── SampleFolder/
```

> **Note:** `file_log.txt` is generated automatically after running the program.

---

## ▶️ How to Run

1. Clone this repository.

```bash
git clone https://github.com/yourusername/InternSpark-Python-Internship.git
```

2. Navigate to Task 1.

```bash
cd Task-1-Python-Automation-Script
```

3. Run the program.

```bash
python organizer.py
```

4. Enter the folder path when prompted.

Example:

```
C:\Users\YourName\Desktop\TestFolder
```

---

## 📥 Sample Input

```
Enter folder path:
C:\Users\YourName\Desktop\TestFolder
```

---

## 📤 Sample Output

```
Moved image.jpg -> Images
Moved resume.pdf -> Documents
Moved notes.txt -> Documents
Moved song.mp3 -> Audio
Moved movie.mp4 -> Videos
Moved project.zip -> Others

------------------------------------------
Total Files Processed : 6
------------------------------------------
Organization Completed Successfully!

Log file created at:
C:\Users\YourName\Desktop\TestFolder\file_log.txt
```

---

## 📝 Sample Log File

After execution, a log file named **file_log.txt** is automatically created inside the selected folder.

Example:

```
2026-07-24 10:15:32 - Moved image.jpg to Images
2026-07-24 10:15:32 - Moved resume.pdf to Documents
2026-07-24 10:15:33 - Moved notes.txt to Documents
2026-07-24 10:15:33 - Moved song.mp3 to Audio
2026-07-24 10:15:34 - Moved movie.mp4 to Videos
2026-07-24 10:15:35 - Moved project.zip to Others
```

---

## 📸 Screenshots

## 📌 Future Improvements

- Support more file formats.
- Add a graphical user interface (GUI).
- Allow users to define custom file categories.
- Display progress while organizing large folders.

---

## 👨‍💻 Author

**Manikanta**

Python Internship – InternSpark