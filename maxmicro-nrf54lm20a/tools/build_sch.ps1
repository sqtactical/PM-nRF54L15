$k="C:\Program Files\KiCad\10.0\bin"
& "$k\python.exe" tools\gen_sch.py; if ($LASTEXITCODE) { exit 1 }
& "$k\kicad-cli.exe" sch upgrade hardware\promicro_nrf54.kicad_sch | Out-Null
& "$k\kicad-cli.exe" sch erc --severity-all --format json -o "$env:TEMP\erc.json" hardware\promicro_nrf54.kicad_sch
& "$k\kicad-cli.exe" sch export netlist --format kicadxml -o tools\netlist.xml hardware\promicro_nrf54.kicad_sch
$j=Get-Content "$env:TEMP\erc.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$j.sheets.violations | ForEach-Object { "$($_.severity) $($_.type): $($_.description) | " + (($_.items | ForEach-Object { $_.description }) -join ' ; ') }
