$env:PM_2L = "1"
# Genera fabricacion\ : gerbers, taladros, BOM, CPL y PDF del esquema
$k = "C:\Program Files\KiCad\10.0\bin"; $b = "hardware\promicro_nrf54.kicad_pcb"; $o = "fabricacion"
New-Item -ItemType Directory -Force "$o\gerbers" | Out-Null
& "$k\kicad-cli.exe" pcb export gerbers --layers "F.Cu,$(if ($env:PM_2L -ne '1') { 'In1.Cu,In2.Cu,' })B.Cu,F.Paste,B.Paste,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts" --subtract-soldermask -o "$o\gerbers\" $b | Select-Object -Last 1
& "$k\kicad-cli.exe" pcb export drill --format excellon --excellon-separate-th -o "$o\gerbers\" $b | Select-Object -Last 1
& "$k\kicad-cli.exe" pcb export pos --format csv --units mm --side both --exclude-dnp -o "$env:TEMP\pos.csv" $b | Select-Object -Last 1
& "$k\kicad-cli.exe" sch export pdf -o "$o\esquema.pdf" hardware\promicro_nrf54.kicad_sch | Select-Object -Last 1
Compress-Archive -Path "$o\gerbers\*" -DestinationPath "$o\gerbers.zip" -Force
Import-Csv "$env:TEMP\pos.csv" | Where-Object { $_.Ref -notmatch '^(TP|J2|J3|J4|U1$)' } | ForEach-Object {
  [pscustomobject]@{ Designator = $_.Ref; 'Mid X' = $_.PosX; 'Mid Y' = $_.PosY; Layer = $(if ($_.Side -eq 'top') { 'Top' } else { 'Bottom' }); Rotation = $_.Rot }
} | Export-Csv "$o\CPL.csv" -NoTypeInformation -Encoding utf8
@'
import csv, sys
sys.path.insert(0, "tools")
from design import COMPS, LCSC
g = {}
for c in COMPS:
    if c["ref"].startswith("TP") or c["ref"] in ("J2", "J3", "J4", "JP1", "U1"): continue
    g.setdefault((c["val"], c["mpn"], c["fp"].split(":")[1], LCSC.get(c["ref"], "")), []).append((c["ref"], c["pcb"][3]))
with open("fabricacion/BOM.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #", "MPN / nota", "Cantidad", "Cara"])
    for (v, m, fp, lc), r in g.items(): w.writerow([v, ",".join(x[0] for x in r), fp, lc, m, len(r), "/".join(sorted({x[1] for x in r}))])
'@ | & "$k\python.exe" -
Get-ChildItem $o -Recurse -File | Select-Object Name, Length
