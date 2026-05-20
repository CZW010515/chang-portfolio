$Root = (Get-Item -LiteralPath $PSScriptRoot).Parent.FullName
$example = Join-Path $Root 'server\.env.example'
$target = Join-Path $Root 'server\.env'
if ((Test-Path -LiteralPath $example) -and -not (Test-Path -LiteralPath $target)) {
  Copy-Item -LiteralPath $example -Destination $target
  Write-Host '[ok] server/.env'
} else {
  Write-Host 'server/.env already exists or .env.example missing.'
}
Write-Host 'Edit server/.env before running the API.'
