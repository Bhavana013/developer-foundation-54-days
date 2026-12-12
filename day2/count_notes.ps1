$notesFile = Join-Path $PSScriptRoot "notes.txt"

if (-not (Test-Path -LiteralPath $notesFile -PathType Leaf)) {
    throw "Notes file not found: $notesFile"
}

$lineCount = (Get-Content -LiteralPath $notesFile | Measure-Object -Line).Lines
Write-Output "notes.txt contains $lineCount lines."
