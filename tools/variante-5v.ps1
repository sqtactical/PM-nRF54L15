# Rehace PLACA-5V, junto a su placa normal (pin RAW = salida de 5 V), desde los mismos archivos que la version normal.
# Uso: powershell -ExecutionPolicy Bypass -File tools\variante-5v.ps1 D
param([Parameter(Mandatory = $true)][string]$Placa)
$raiz = Split-Path $PSScriptRoot; $origen = (Get-Item "$raiz\rev-*\$Placa", "$raiz\maxmicro\$Placa" -ErrorAction SilentlyContinue | Select-Object -First 1).FullName
if (-not $origen -or -not (Test-Path "$origen\tools\route_5v.json")) { "No hay version -5V de $Placa"; exit 1 }
$w = Join-Path $env:TEMP "pm5v_$Placa"; New-Item -ItemType Directory -Force "$w\hardware", "$w\tools", "$w\docs" | Out-Null
Copy-Item "$origen\tools\*.*" "$w\tools" -Force; Copy-Item "$origen\hardware\promicro_nrf54.kicad_pro" "$w\hardware" -Force
$k = "C:\Program Files\KiCad\10.0\bin"; $env:PM_5V = "1"; Push-Location $w
try {
  powershell -NoProfile -ExecutionPolicy Bypass -File tools\build_sch.ps1
  & "$k\python.exe" tools\gen_pcb.py place; & "$k\python.exe" tools\gen_pcb.py finish
  & "$k\kicad-cli.exe" pcb drc --severity-all --schematic-parity --exit-code-violations -o drc.txt hardware\promicro_nrf54.kicad_pcb
  if ($LASTEXITCODE) { "El DRC falla: mira $w\drc.txt. No se ha copiado nada."; exit 1 }
  powershell -NoProfile -ExecutionPolicy Bypass -File tools\export.ps1 | Out-Null
  $d = "$origen-5V"; New-Item -ItemType Directory -Force "$d\hardware", "$d\fabricacion" | Out-Null
  Get-ChildItem hardware | Where-Object Extension -notin '.kicad_prl', '.lck' | Copy-Item -Destination "$d\hardware" -Recurse -Force
  Copy-Item fabricacion\gerbers.zip, fabricacion\BOM.csv, fabricacion\CPL.csv, fabricacion\esquema.pdf "$d\fabricacion" -Force
  "Listo: $d. El archivo de easyeda\ no se rehace aqui."
} finally { Pop-Location; Remove-Item Env:\PM_5V }
