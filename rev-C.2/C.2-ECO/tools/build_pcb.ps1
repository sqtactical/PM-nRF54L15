param([int]$Seed = 0, [switch]$NoRoute)
$k = "C:\Program Files\KiCad\10.0\bin"; $b = "hardware\promicro_nrf54.kicad_pcb"
& "$k\python.exe" tools\gen_pcb.py place; if ($LASTEXITCODE) { exit 1 }
if (-not $NoRoute) { node tools\route_multi.js $Seed; if ($LASTEXITCODE) { exit 1 } }
& "$k\python.exe" tools\gen_pcb.py finish; if ($LASTEXITCODE) { exit 1 }
& "$k\kicad-cli.exe" pcb drc --severity-all --schematic-parity --format json -o "$env:TEMP\drc.json" $b
$j = Get-Content "$env:TEMP\drc.json" -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($s in 'violations', 'unconnected_items', 'schematic_parity') {
  $l = @($j.$s | Where-Object { $_ }); "== $s : $($l.Count)"
  $l | Group-Object type | ForEach-Object { "  $($_.Count) x $($_.Name) [$($_.Group[0].severity)]" }
  $l | Select-Object -First 25 | ForEach-Object { "  - $($_.type): $($_.description) | " + (($_.items | ForEach-Object { "$($_.description) @$([math]::Round($_.pos.x-100,2)),$([math]::Round($_.pos.y-60,2))" }) -join ' ; ') }
}
