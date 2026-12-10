# Day 2 – Command Line Fluency
## Week 1: Developer Foundations

### Objective
To learn command-line navigation, file operations, searching files, using pipes, and writing a PowerShell script to automate a task.

---

## 1. Directory Navigation

I practised navigating through folders using PowerShell.

### Commands Used

| Command | Explanation |
|---|---|
| `pwd` | Displays the current working directory. |
| `ls` | Lists files and folders. |
| `cd day2` | Moves into the Day 2 folder. |
| `cd ..` | Moves back to the parent folder. |
| `tree /F` | Displays the folder structure with files. |

---

## 2. File Operations

I learned how to create, write, read, and search files.

| Command | Explanation |
|---|---|
| `New-Item notes.txt -ItemType File` | Creates a new text file. |
| `Set-Content notes.txt "Hello"` | Writes content into a file. |
| `Get-Content notes.txt` | Reads the contents of a file. |
| `Select-String -Path notes.txt -Pattern "Hello"` | Searches for a particular word in a file. |

---

## 3. Pipes and Searching

A pipe (`|`) passes the output of one command as input to another command.

### Example 1

```powershell
ls | Select-Object Name
```

**Explanation:**
- `ls` lists files and folders.
- `|` passes the output.
- `Select-Object Name` displays only the names.

### Example 2

```powershell
Get-Content notes.txt | Select-String "Day"
```

**Explanation:**
- `Get-Content` reads the file.
- `Select-String` searches for the word "Day".
- The matching line is displayed.

### Grep

`grep` is a text-search command commonly used in Linux. In PowerShell, I used `Select-String` for similar searching functionality.

---

## 4. PowerShell Automation Script

### Project: Automatic Folder Backup

**File name:** `backup.ps1`

**Objective:** To automatically create a backup of the Day 2 folder.

## code basics

### Line-by-Line Code Explanation

The variable `$folder` stores the name of the folder as "Backup". The `if` statement checks whether the folder exists using `Test-Path`. The `!` operator means NOT, so if the folder does not exist, `New-Item -ItemType Directory -Path $folder` creates a new folder. `Write-Output` displays a message saying "Backup folder created!". If the folder already exists, the `else` block executes and displays "Backup folder already exists!". This script helps automate folder creation and avoids creating the same folder repeatedly.

### Code

```powershell
# Get the location of the Day 2 folder
$source = $PSScriptRoot

# Create a backup folder in the main project
$backup = Join-Path (Split-Path -Parent $source) "backups"

# Create the backup folder if it does not exist
New-Item -ItemType Directory -Force -Path $backup | Out-Null

# Add date and time to the backup name
$date = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"

# Give a name to the backup
$backupName = "Day2_Backup_$date"

# Copy all Day 2 files into the backup folder
Copy-Item -Path $source -Destination (Join-Path $backup $backupName) -Recurse

# Display the success message
Write-Host "Backup created successfully!"
```

### Line-by-Line Explanation

| Code | Explanation |
|---|---|
| `$source = $PSScriptRoot` | Gets the location of the script's folder. |
| `$backup = Join-Path ...` | Creates the backup folder path in the main project directory. |
| `New-Item` | Creates the backup directory if it does not already exist. |
| `-Force` | Allows the directory to exist without causing an error. |
| `Out-Null` | Hides unnecessary command output. |
| `Get-Date` | Gets the current date and time. |
| `$backupName` | Stores the backup folder name. |
| `Copy-Item` | Copies the Day 2 folder into the backup location. |
| `-Recurse` | Copies all files and subfolders. |
| `Write-Host` | Displays the success message. |

### How to Run the Script

```powershell
.\day2\backup.ps1
```

### Expected Output

```text
Backup created successfully!
```

### Result

A `backups` folder is created in the main project directory. It contains a timestamped copy of the Day 2 folder.

---

## 5. Python Practice – Closest Pair Problem

### Objective

To practise finding two numbers that have the smallest absolute difference in a list.

### Steps Followed

1. Take a list of numbers.
2. Sort the numbers.
3. Compare neighbouring elements.
4. Calculate their absolute difference.
5. Find the pair with the smallest difference.
6. Return the closest pair.

### Example Input

```python
numbers = [10, 3, 8, 20, 9, 15]
```

### Expected Output

```text
(8, 9)
```

**Explanation:**

After sorting, the list becomes:

```text
[3, 8, 9, 10, 15, 20]
```

The smallest difference is between 8 and 9.

---

## 6. Commands Summary

| Command | Purpose |
|---|---|
| `pwd` | Check current directory |
| `ls` | List files and folders |
| `cd` | Change directory |
| `cd ..` | Move to parent directory |
| `tree /F` | Display folder structure |
| `New-Item` | Create files or folders |
| `Set-Content` | Write content into a file |
| `Get-Content` | Read file contents |
| `Select-String` | Search for text |
| `Select-Object` | Select specific properties |
| `Join-Path` | Combine folder and file paths |
| `Get-Date` | Get current date and time |
| `Copy-Item` | Copy files and folders |
| `Write-Host` | Display messages |
| `mkdir` | Create a directory |

---

## 7. What I Learned

- Learned how to navigate directories using PowerShell.
- Practised creating, reading, and searching files.
- Understood how pipes work.
- Learned text searching using Select-String.
- Created a PowerShell script for automatic folder backups.
- Practised Python logic using the closest-pair problem.

---

## 8. Final Outcome

Successfully practised command-line operations, file management, pipes, searching, and PowerShell scripting.

**Day 2 – Command Line Fluency**