# Importa la ruta de route_out.json (si esta completa), pasa DRC y renderiza.
$k = "C:\Program Files\KiCad\10.0\bin"
if ((Get-Content tools\route_out.json -Raw) -notmatch '^\{"bad":0') { "ruta incompleta"; exit 1 }
& "$k\python.exe" tools\gen_pcb.py place; & "$k\python.exe" tools\gen_pcb.py finish
& "$k\kicad-cli.exe" pcb drc --severity-all --schematic-parity --format json -o "$env:TEMP\drcD.json" hardware\promicro_nrf54.kicad_pcb
& "$k\python.exe" -c "import json,os;d=json.load(open(os.environ['TEMP']+'/drcD.json',encoding='utf-8'));[print(s,len(d[s]),*['\n  '+v['type']+' '+v['severity']+' '+'; '.join('%s @%.2f,%.2f'%(i['description'],i['pos']['x']-100,i['pos']['y']-60) for i in v['items']) for v in d[s]]) for s in ('violations','unconnected_items','schematic_parity')]"
foreach ($s in 'top', 'bottom') { & "$k\kicad-cli.exe" pcb render --side $s -w 900 -h 1350 -o "docs\$s.png" hardware\promicro_nrf54.kicad_pcb | Select-Object -Last 1 }
