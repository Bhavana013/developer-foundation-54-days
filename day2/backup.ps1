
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
