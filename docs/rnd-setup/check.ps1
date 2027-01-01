# Xem máy này còn thiếu gì. Chỉ đọc, không cài và không sửa gì. Không in giá trị của khóa.
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
$rows = New-Object System.Collections.ArrayList
function Add-Row($Group, $Name, $Ok, $Note = '') {
    [void]$rows.Add([pscustomobject]@{ Muc = $Group; Ten = $Name; Co = $(if ($Ok) { 'co' } else { 'THIEU' }); GhiChu = $Note })
}
function Add-Command($Group, $Name, $Note = '') { Add-Row $Group $Name ([bool](Get-Command $Name -ErrorAction SilentlyContinue)) $Note }
function Test-Any($Paths) { [bool]($Paths | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1) }
function Get-Setting($Name) {
    foreach ($scope in 'Process', 'User', 'Machine') { $v = [Environment]::GetEnvironmentVariable($Name, $scope); if ($v) { return $v } }
}

foreach ($c in 'git', 'npm', 'claude') { Add-Command 'base' $c }
$node = if (Get-Command node -ErrorAction SilentlyContinue) { (node --version) -replace '^v', '' }
Add-Row 'base' 'node >= 22' ($node -and [version]$node -ge [version]'22.0') $node
$python = if (Get-Command python -ErrorAction SilentlyContinue) { (python -I -c "import platform; print(platform.python_version())" 2>$null) }
Add-Row 'base' 'python >= 3.9' ($python -and [version]($python -replace '[^0-9.].*$', '') -ge [version]'3.9') $python
$git = Get-Command git -ErrorAction SilentlyContinue
Add-Row 'base' 'Git Bash' (Test-Any @("$env:ProgramFiles\Git\bin\bash.exe", "$env:LOCALAPPDATA\Programs\Git\bin\bash.exe", $(if ($git) { Join-Path (Split-Path (Split-Path $git.Source)) 'bin\bash.exe' })))
Add-Row 'base' 'Google Chrome' (Test-Any @("$env:ProgramFiles\Google\Chrome\Application\chrome.exe", "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe", "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"))

foreach ($m in '.claude', '.agents') { Add-Row 'visual-explainer' "goi npm ($m)" (Test-Path "$repo\$m\skills\visual-explainer\node_modules\playwright-core") }
$ms = "$repo\.claude\skills\motion-studio"
Add-Row 'motion-studio' 'skill' ((Test-Path "$ms\SKILL.md") -and (Test-Path "$repo\.agents\skills\motion-studio\SKILL.md"))
Add-Row 'motion-studio' 'ffmpeg, ffprobe' ((Test-Path "$ms\node_modules\ffmpeg-static\ffmpeg.exe") -and (Test-Path "$ms\node_modules\@ffprobe-installer\win32-x64\ffprobe.exe"))

$mcp = "$HOME\.blender-mcp\v1.0.3"
Add-Row 'asset-design-3d-object' 'Blender' ((Test-Any @($env:BLENDER_PATH)) -or [bool](Get-ChildItem "$env:ProgramFiles\Blender Foundation\Blender *\blender.exe" -ErrorAction SilentlyContinue))
Add-Row 'asset-design-3d-object' 'may chu va add-on' ((Test-Path "$mcp\venv\Scripts\blender-mcp.exe") -and (Test-Path "$mcp\profile\extensions\user_default\mcp"))

foreach ($p in @('Z3', 'Z3_EXE', 'z3'), @('cvc5', 'CVC5_EXE', 'cvc5'), @('TLC', 'TLA2TOOLS_JAR', ''), @('Lean', 'LEAN_EXE', 'lean')) {
    $v = Get-Setting $p[1]
    Add-Row 'formal-verification' $p[0] (($v -and (Test-Path $v)) -or ($p[2] -and [bool](Get-Command $p[2] -ErrorAction SilentlyContinue))) $p[1]
}
Add-Command 'formal-verification' 'java' 'cho TLC'
Add-Command 'formal-verification' 'docker' 'cho Rocq'

foreach ($c in 'codex', 'opencode', 'agy', 'herdr') { Add-Command 'other-agents' $c }
Add-Command 'desktop-control' 'agent-desktop'
Add-Row 'other-agents' 'hc (HAD)' (Test-Any @("$env:LOCALAPPDATA\Programs\herdr-core\hc.exe"))

foreach ($c in 'gh', 'uv') { Add-Command 'accounts' $c }
foreach ($m in 'pypdf', 'pdfplumber') {
    $ok = $false
    if ($python) { python -I -c "import importlib.util,sys; sys.exit(importlib.util.find_spec('$m') is None)" 2>$null; $ok = $LASTEXITCODE -eq 0 }
    Add-Row 'prd-research' "python: $m" $ok
}
Add-Row 'typesafe-ai' 'TYPESAFE_API_KEY' ([bool](Get-Setting 'TYPESAFE_API_KEY')) 'khong in gia tri'
Add-Row 'accounts' 'FIGMA_TOKEN' ([bool](Get-Setting 'FIGMA_TOKEN')) 'khong in gia tri'

$rows | Format-Table Muc, Ten, Co, GhiChu -AutoSize
$missing = @($rows | Where-Object { $_.Co -ne 'co' })
"Thieu $($missing.Count) tren $($rows.Count). Cach cai: .agents/skills/<Muc>/setup, hoac docs/rnd-setup/<Muc>. Chi muc base la bat buoc; muc khac chi can khi ban dung."
if ($missing | Where-Object { $_.Muc -eq 'base' }) { exit 1 }
exit 0
