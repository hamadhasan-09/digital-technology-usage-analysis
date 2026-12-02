$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $PSScriptRoot
$dataFolder = Join-Path $projectRoot "data"
$databasePath = Join-Path $dataFolder "student_usage.accdb"

New-Item -ItemType Directory -Force -Path $dataFolder | Out-Null

if (Test-Path $databasePath) {
    Write-Host "Access database already exists: $databasePath"
    exit 0
}

try {
    $access = New-Object -ComObject Access.Application
    $access.NewCurrentDatabase($databasePath)
    $access.CloseCurrentDatabase()
    $access.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($access) | Out-Null
    Write-Host "Created Access database: $databasePath"
    Write-Host "Run python app.py to create the table and insert 40 sample records."
}
catch {
    Write-Error "Could not create the Access file. Microsoft Access must be installed. Details: $($_.Exception.Message)"
    exit 1
}
