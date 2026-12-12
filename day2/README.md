# Day 2 - Command Line

I practiced moving around folders, creating files, and searching for text.

In PowerShell, move into this folder and try:

```powershell
Get-Location
Get-ChildItem
New-Item sample.txt -ItemType File -Force
Set-Content sample.txt "Hello"
Get-Content sample.txt | Select-String "Hello"
```

In Git Bash, search the notes with:

```bash
grep -n "Day" notes.txt
```

From the project folder, run the small script that counts the notes lines:

```powershell
.\day2\count_notes.ps1
```

For extra practice, write the closest-pair function yourself without AI and explain each line to your mentor.
