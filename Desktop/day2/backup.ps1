$folder = "Backup"

if (!(Test-Path $folder)) {
    New-Item -ItemType Directory -Path $folder
}

Write-Output "Backup folder created!"
