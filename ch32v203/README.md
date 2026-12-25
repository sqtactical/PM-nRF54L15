[← Volver al inicio](../README.md) · [🇬🇧 English](README.en.md)

# PM-nRF54L15 · variante CH32V203 (rev D)

![Las dos caras de la placa](docs/caras.png)

Placa de 18 × 33 mm (38,2 mm con la antena del 54LP), 4 capas, con las filas de pines a 15,24 mm. Los pines siguen el orden del **Pro Micro nRF52840** (nice!nano, SuperMini) y las funciones de la variante `nrf52_promicro_diy_tcxo` de Meshtastic, la que usan las placas fakeTec.

- **Módulo**: E73-2G4M54LP(15) (antena PCB) o E73-2G4M08S1FX (conector IPEX). Mismos 40 pads.
- **USB**: CH32V203G6U6. El nRF54L15 no tiene USB; este chip hace de puerto serie y de programador SWD (CMSIS-DAP).
- **USB-C empotrado**, módulo en el borde opuesto y cara inferior sin componentes.
- **Estado**: diseñada y revisada con ERC/DRC. **No fabricada ni probada. Falta escribir la variante de Meshtastic para esta placa.**

## Pinout (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

El número es el de la serigrafía del Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04).

| Izquierda | Función | nRF54L15 | | Derecha | Función | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | 5 V del USB o batería, tras diodo | |
| 008 | Serial2 TX | P1.06 | | GND | | |
| GND | | | | RST | Reset | nRESET |
| GND | | | | VCC | **3,3 V** | |
| 017 | RXEN | P2.03 | | 031 | Batería (ADC) | P1.13 (AIN6) |
| 020 | GPS TX (sale del micro) | P1.07 | | 029 | BUSY | P1.12 |
| 022 | GPS RX (entra al micro) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P2.08 | | 115 | MOSI | P2.02 |
| 100 | Botón | P0.01 | | 113 | CS | P1.10 |
| 011 | SCL | P0.04 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.03 | | 010 | DIO1 | P1.09 |
| 106 | Libre | P0.00 | | 009 | Reset de la radio | P2.07 |

Internos: LED P2.00 (activo alto), consola y DFU con el CH32 en P1.04 (TX del nRF) y P1.14 (RX del nRF).

## Diferencias con el Pro Micro nRF52840

- **Faltan los 3 pads centrales** (101, 102, 107): ese sitio lo ocupa el módulo. Afecta a la pantalla E-ink y al encoder de algunas fakeTec.
- **VCC está siempre encendido.** En el original se puede cortar con P0.13.
- **RXEN, GPS EN y el reset de la radio** están en el puerto P2, que no genera interrupciones. Son salidas, así que no afecta.
- **La placa no mide la batería por dentro.** Usa el divisor que lleva la placa base en el pin 031, como espera Meshtastic. Sin ese divisor no hay lectura.
- **RAW admite 5,5 V como máximo.** Lógica de 3,3 V; ningún pin admite 5 V.

## Firmware de Meshtastic

El soporte del nRF54L15 está en la rama `develop` de [meshtastic/firmware](https://github.com/meshtastic/firmware/tree/develop/variants/nrf54l15), no en `master` (consultado el 25/12/2026). No existe variante para esta placa.

La mejor base es [`xiao_nrf54l15`](https://github.com/meshtastic/firmware/tree/develop/variants/nrf54l15/xiao_nrf54l15):

| Señal | XIAO + LR2021 | Esta placa |
|---|---|---|
| SCK / MOSI / MISO | P2.01 / P2.02 / P2.04 | igual |
| CS | P1.07 | P1.10 |
| BUSY | P1.05 | P1.12 |
| IRQ | P1.04 (DIO8 de la radio) | P1.09 |
| Reset de la radio | P1.06 | P2.07 |
| Consola TX / RX | P1.09 / P1.08 | P1.04 / P1.14 |
| I2C SDA / SCL | P1.10 / P1.11 | P0.03 / P0.04 |

- Los binarios de la XIAO **no sirven tal cual**: hay que cambiar esos pines y compilar.
- `xiao_nrf54l15` es para SX1262 y `xiao_nrf54l15_lr2021` para la radio LR2021. Elige según la radio.
- El cargador también necesita los pines de consola de esta placa.

## Programación

**1. CH32V203 (una sola vez).** Une el puente `BOOT` (cara inferior), conecta el USB y graba `DAPLink.bin` de [XIVN1987/DAPLink](https://github.com/XIVN1987/DAPLink) (carpeta `CH32V203`) con WCHISPTool. Quita el puente y reconecta.

**2. nRF54L15, primera vez.** Con el CH32 grabado, por el mismo USB y con pyOCD:

```powershell
pyocd load -t nrf54l --erase chip bootloader.hex
```

Después se carga el SoftDevice con `--erase sector`. Hay una incidencia abierta de pyOCD sobre la carga en nRF54L ([#1985](https://github.com/pyocd/pyOCD/issues/1985)): si falla, usa una sonda externa en los pads `DIO` y `CLK`.

**3. Actualizaciones.** Por puerto serie (DFU) o por Bluetooth, con el [cargador de Meshtastic](https://github.com/meshtastic/nRF54_Bootloader).

El CH32 solo se alimenta del USB. Con batería queda apagado, y U6 y Q1 lo separan del nRF.

## Alimentación

- Batería LiPo de una celda en **B+** (encima de RAW) y **B-** (encima de 006). **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `300mA` (JP1, cara inferior) sube a unos 296 mA, solo para baterías de 300 mAh o más.
- Solo carga desde el USB, no desde RAW.

## Fabricación

- `fabricacion/gerbers.zip`: 4 capas, 1,6 mm, pista/separación mínima 0,15/0,13 mm, vía 0,3/0,5 mm.
- `fabricacion/BOM.csv` y `fabricacion/CPL.csv`: montaje solo por la cara superior, modalidad Standard. Revisa las rotaciones en la previsualización.
- La capa interior 2 lleva el plano de 3,3 V y también algunas pistas.
- El módulo E73-2G4M08S1FX (C54582385) hay que pedirlo antes con «Pre-order» en JLCPCB. No tienen el 54LP(15).

## Comprobar antes de pedir

1. Imprimir a escala 1:1 y superponer un Pro Micro nRF52840 y el módulo real.
2. **Conector USB** (C2906290): su plano recomienda placa de 0,8 mm y aquí se usa 1,6 mm para que quede enrasado. Pide una muestra antes de una tirada.
3. Que el fabricante acepte las ranuras metalizadas de 0,6 mm de ancho.

## Regenerar

```powershell
powershell -ExecutionPolicy Bypass -File tools\build_sch.ps1
powershell -ExecutionPolicy Bypass -File tools\build_pcb.ps1
powershell -ExecutionPolicy Bypass -File tools\export.ps1
```

`build_pcb.ps1` borra y rehace el `.kicad_pcb`: no lo ejecutes si has editado la placa a mano. Para rehacer la placa con las pistas ya guardadas en `tools/route_out.json`, usa `tools\build_sch.ps1` y después `tools\check.ps1`.
## EasyEDA

EasyEDA no lee KiCad 10. Importa `easyeda/importar-en-easyeda.zip` (formato KiCad 9) y comprueba que las referencias LCSC coinciden con `fabricacion/BOM.csv`. EasyEDA pierde algunas al importar. También dibuja los textos de la serigrafía más pequeños: aumenta su tamaño un 30 %.
