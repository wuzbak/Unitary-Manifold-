param(
    [Parameter(Mandatory=$true)][string]$Archive,
    [Parameter(Mandatory=$true)][string]$Destination
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path -LiteralPath $Archive -PathType Leaf)) {
    throw "Node archive is missing."
}
if (Test-Path -LiteralPath $Destination) {
    throw "Node extraction destination already exists."
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Directory]::CreateDirectory($Destination) | Out-Null
[System.IO.Compression.ZipFile]::ExtractToDirectory($Archive, $Destination)
