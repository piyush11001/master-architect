<#
  master-architect installer (Windows PowerShell 5.1+).
  Usage (from the unzipped package folder):
      powershell -ExecutionPolicy Bypass -File .\install.ps1                 # Claude Code (default)
      powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all     # Claude Code + Codex + Copilot CLI
      powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target codex
  Targets: claude | codex | copilot | all
  An existing master-architect skill is backed up as a zip to ~/.claude/skill-backups before it is replaced.
#>
param([ValidateSet('claude', 'codex', 'copilot', 'all')][string]$Target = 'claude')

$ErrorActionPreference = 'Stop'
$pkg = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $pkg 'master-architect'
if (-not (Test-Path (Join-Path $src 'SKILL.md'))) { throw "master-architect\SKILL.md not found next to install.ps1" }

$homeDir = $env:USERPROFILE
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupDir = Join-Path $homeDir '.claude\skill-backups'

function Install-SkillTo([string]$skillsRoot, [string]$label) {
    New-Item -ItemType Directory -Force $skillsRoot | Out-Null
    $dest = Join-Path $skillsRoot 'master-architect'
    if (Test-Path $dest) {
        New-Item -ItemType Directory -Force $backupDir | Out-Null
        $zip = Join-Path $backupDir "master-architect_${label}_$stamp.zip"
        Compress-Archive -Path $dest -DestinationPath $zip -Force
        Remove-Item -Recurse -Force $dest
        Write-Host "  backed up old skill -> $zip"
    }
    Copy-Item $src -Destination $dest -Recurse
    Get-ChildItem $dest -Recurse -Directory -Filter '__pycache__' | Remove-Item -Recurse -Force
    Write-Host "  installed skill -> $dest"
}

function Install-Agents([string]$agentsRoot) {
    New-Item -ItemType Directory -Force $agentsRoot | Out-Null
    Get-ChildItem (Join-Path $src 'agents') -Filter 'ma-*.md' | ForEach-Object {
        Copy-Item $_.FullName -Destination (Join-Path $agentsRoot $_.Name) -Force
    }
    Write-Host "  installed 10 agents -> $agentsRoot"
}

if ($Target -in 'claude', 'all') {
    Write-Host 'Claude Code:'
    Install-SkillTo (Join-Path $homeDir '.claude\skills') 'claude'
    Install-Agents (Join-Path $homeDir '.claude\agents')
}
if ($Target -in 'codex', 'all') {
    Write-Host 'OpenAI Codex CLI:'
    Install-SkillTo (Join-Path $homeDir '.codex\skills') 'codex'
}
if ($Target -in 'copilot', 'all') {
    Write-Host 'GitHub Copilot CLI:'
    Install-SkillTo (Join-Path $homeDir '.copilot\skills') 'copilot'
}

Write-Host ''
Write-Host 'Python libraries used by the scripts: pip install ezdxf shapely matplotlib'
Write-Host 'Check the install:  python "%USERPROFILE%\.claude\skills\master-architect\scripts\validate_skill.py" --run-tests'
Write-Host 'Done. Restart the AI app so it loads the skill.'
