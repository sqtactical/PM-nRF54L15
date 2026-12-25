[← Volver al inicio](../README.md) · [🇬🇧 English](README.en.md)

# PM-nRF54L15 · variante STM32C071 (rev C.2)

![Las dos caras de la placa](docs/caras.png)

Es la rev C (STM32, USB-C empotrado y cara inferior plana) con el **pinout de Meshtastic** en vez del de Arduino. Por fuera tiene los mismos pines que la [variante CH32V203](../ch32v203/README.md); el chip USB es un **STM32C071G8U6**.

- **Módulo**: E73-2G4M54LP(15) (antena PCB) o E73-2G4M08S1FX (conector IPEX). Mismos 40 pads.
- **Estado**: diseñada y revisada con ERC/DRC. **No fabricada ni probada.**
- **Firmware del nRF**: la variante de [Meshtastic y Jentastic](../firmware/README.md) compila, sin probar.
- **Falta el firmware del STM32.** Sin él no hay puerto serie ni programación por USB; el nRF solo se puede grabar con una sonda externa.

## Pinout (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

| Izquierda | Función | nRF54L15 | | Derecha | Función | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | 5 V del USB o batería, tras diodo | |
| 008 | Serial2 TX | P1.06 | | GND | | |
| GND | | | | RST | Reset | nRESET |
| GND | | | | VCC | **3,3 V** | |
| 017 | RXEN | P2.03 | | 031 | Batería (ADC) | P1.14 (AIN7) |
| 020 | GPS TX (sale del micro) | P1.07 | | 029 | BUSY | P1.13 |
| 022 | GPS RX (entra al micro) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P2.08 | | 115 | MOSI | P2.02 |
| 100 | Botón | P0.01 | | 113 | CS | P1.10 |
| 011 | SCL | P0.04 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.03 | | 010 | DIO1 | P1.09 |
| 106 | Libre | P0.00 | | 009 | Reset de la radio | P2.07 |

Internos del nRF: LED P2.00 (activo alto), batería/2 en P1.04 (AIN0), consola con el STM32 en P1.12 (TX del nRF) y P1.11 (RX del nRF).

## Conexiones del STM32

| Pin | Función |
|---|---|
| PB6 / PB7 | TX / RX hacia el nRF |
| PA2 / PA3 | SWDIO / SWCLK del nRF |
| PB8 | nRESET del nRF, en drenador abierto |
| PA0 | Detección de USB (WKUP1) |

## Qué tiene que hacer el firmware

1. Puente USB ↔ serie (CDC) y programador CMSIS-DAP.
2. Dormir el STM32 en Shutdown cuando no hay USB y despertarlo por PA0. Está siempre alimentado, así que si no se duerme gasta batería.

## Programación

- **STM32**: con la memoria vacía arranca en DFU por USB y se graba con STM32CubeProgrammer. Si reinicias sin haberlo grabado, desconecta batería y USB antes de reintentar. Los pads `SD`, `BT` y `RS` de la cara inferior son SWDIO, BOOT0 y NRST.
- **nRF54L15**: con una sonda externa en los pads `DIO` y `CLK`, o por USB cuando exista el firmware CMSIS-DAP.

## Alimentación

- Batería LiPo de una celda en **B+** (encima de RAW) y **B-** (encima de 006). **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `300mA` (JP1, cara inferior) sube a unos 296 mA, solo para baterías de 300 mAh o más.
- RAW admite 5,5 V como máximo. Solo carga desde el USB, no desde RAW.

## Fabricación

Igual que la [variante CH32V203](../ch32v203/README.md#fabricación), con los archivos de esta carpeta: `fabricacion/gerbers.zip`, `BOM.csv` y `CPL.csv`. Lee también su lista de [comprobaciones antes de pedir](../ch32v203/README.md#comprobar-antes-de-pedir).

Para EasyEDA, importa `easyeda/importar-en-easyeda.zip` (formato KiCad 9) y comprueba que las referencias LCSC coinciden con `fabricacion/BOM.csv`. EasyEDA pierde algunas al importar. También dibuja los textos de la serigrafía más pequeños: aumenta su tamaño un 30 %.
