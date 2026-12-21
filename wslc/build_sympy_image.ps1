Push-Location $PSScriptRoot
try {
    wslc build --tag python-sympy:3.16-rc-trixie .
    if ($LASTEXITCODE -ne 0) {
        throw "ERROR: wslc build failed with exit code $LASTEXITCODE"
    }
}
finally {
    Pop-Location
}