[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [string]$ScriptFile
)

if (-not $ScriptFile) {
    throw "Usage: .\wslc\Run-PythonWithWslc.ps1 <python-script>"
}

if (-not (Get-Command wslc -ErrorAction SilentlyContinue)) {
    throw "ERROR: wslc is not installed or is not available in PATH."
}

$resolvedScript = Resolve-Path -LiteralPath $ScriptFile -ErrorAction SilentlyContinue
if (-not $resolvedScript) {
    throw "ERROR: Python script not found: $ScriptFile"
}

if ($resolvedScript.ProviderPath -notlike "*.py") {
    throw "ERROR: The script must be a Python file: $ScriptFile"
}

$scriptPath = $resolvedScript.ProviderPath
$scriptDirectory = Split-Path -Parent $scriptPath
$scriptName = Split-Path -Leaf $scriptPath

wslc run --rm --user 1000:1000 --volume "${scriptDirectory}:/app" python-sympy:3.16-rc-trixie python "/app/$scriptName"
if ($LASTEXITCODE -ne 0) {
    throw "ERROR: wslc run failed with exit code $LASTEXITCODE"
}
