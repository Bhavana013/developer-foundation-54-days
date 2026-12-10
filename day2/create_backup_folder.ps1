
# Store the folder name
$folder = "Backup"

# Check whether the folder exists
if (!(Test-Path $folder)) {

    # Create the folder
    New-Item -ItemType Directory -Path $folder

    Write-Output "Backup folder created!"
}
else {
    Write-Output "Backup folder already exists!"
}
