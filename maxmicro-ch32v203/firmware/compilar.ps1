# Compila DAPLink para la MaxMicro D con el oscilador Y1 de 8 MHz. No modifica la copia de DAPLink.
# Uso: compilar.ps1 -DAPLink <copia de github.com/XIVN1987/DAPLink> [-Gcc <carpeta bin>] [-Prefijo riscv32-esp-elf-]
param(
    [Parameter(Mandatory)][string]$DAPLink,
    [string]$Gcc = "$env:USERPROFILE\.platformio\packages\toolchain-riscv32-esp\bin",
    [string]$Prefijo = 'riscv32-esp-elf-',
    [string]$Salida
)
$ErrorActionPreference = 'Stop'
if (-not $Salida) { $Salida = $PSScriptRoot }
$ch = (Resolve-Path "$DAPLink\CH32V203").Path; $dap = (Resolve-Path "$DAPLink\DAP").Path
$cc = "$Gcc\${Prefijo}gcc.exe"
$obj = Join-Path $env:TEMP "maxmicro-d-daplink-$PID"; New-Item -ItemType Directory -Force $obj | Out-Null

$opt = '-march=rv32imc','-mabi=ilp32','-O1','-fno-strict-aliasing','-std=gnu99','-fsigned-char','-ffunction-sections',
       '-fdata-sections','-fno-common','-fmessage-length=0','-w','-include',"$PSScriptRoot\gcc_estandar.h"
$inc = 'src\Peripheral','src\Startup','src\USBLib','src\USBUsr','src' | ForEach-Object { "-I$ch\$_" }
$inc += "-I$dap\Include"

$src = @(Get-ChildItem "$ch\src" -Recurse -Filter *.c) + @(Get-ChildItem "$dap\Source" -Filter *.c) +
       @(Get-Item "$ch\src\Startup\startup_ch32v20x_D6.S", "$PSScriptRoot\reloj_y1.c", "$PSScriptRoot\interrupciones.S")
$objs = foreach ($a in $src) {
    $x = @(); $op = $opt
    if ($a.Name -eq 'system_ch32v20x.c') { $x = @('-DSystemInit=SystemInit_HSI') }
    if ($a.Extension -eq '.S') { $op = '-march=rv32imc', '-mabi=ilp32' }
    $s = "$obj\$($a.BaseName).o"
    & $cc @op @x @inc -c $a.FullName -o $s
    if ($LASTEXITCODE) { throw "No compila $($a.Name)" }
    $s
}
$elf = "$obj\daplink.elf"
& $cc -march=rv32imc -mabi=ilp32 -nostartfiles '--specs=nano.specs' '--specs=nosys.specs' '-Wl,--gc-sections' -T "$ch\link.ld" @objs -o $elf
if ($LASTEXITCODE) { throw 'No enlaza' }
& "$Gcc\${Prefijo}objcopy.exe" -O ihex $elf "$Salida\DAPLink-MaxMicro-D-Y1.hex"
& "$Gcc\${Prefijo}objcopy.exe" -O binary $elf "$Salida\DAPLink-MaxMicro-D-Y1.bin"
& "$Gcc\${Prefijo}size.exe" $elf
Remove-Item -Recurse -Force $obj
