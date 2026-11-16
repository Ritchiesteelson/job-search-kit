# Make upload ready PDFs for one job folder (Windows with Microsoft Word and Python).
# Usage: powershell -File tools\make_pdfs.ps1 applications\<job-folder> "Full Name"
# Needs cv.md (and optionally cover-letter.md) in that folder.
# Creates "<Full Name> CV.pdf" and "<Full Name> Cover Letter.pdf".
param(
  [Parameter(Mandatory=$true)][string]$JobFolder,
  [Parameter(Mandatory=$true)][string]$FullName
)
$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
$dir = (Resolve-Path (Join-Path $root $JobFolder)).Path
$pairs = @()
if (Test-Path (Join-Path $dir "cv.md")) { $pairs += ,@("cv", "$FullName CV.pdf") }
if (Test-Path (Join-Path $dir "cover-letter.md")) { $pairs += ,@("cover-letter", "$FullName Cover Letter.pdf") }
if ($pairs.Count -eq 0) { throw "No cv.md or cover-letter.md in $dir" }

$py = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } else { "python" }
& $py (Join-Path $PSScriptRoot "md_to_docx.py") @($pairs | ForEach-Object { Join-Path $dir ($_[0] + ".md") })

$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
  foreach ($pair in $pairs) {
    $doc = $word.Documents.Open((Join-Path $dir ($pair[0] + ".docx")), $false, $true)
    $doc.SaveAs([ref](Join-Path $dir $pair[1]), [ref]17)
    $doc.Close([ref]0)
  }
} finally { $word.Quit() }
Get-ChildItem $dir -Filter *.pdf | Select-Object Name, Length
