[← Rev C.2](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# PM-nRF54L15 · variante STM32C071 (rev C.2)

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.0.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../C.2-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

Es la rev C (STM32, USB-C empotrado y cara inferior plana) con el **pinout de Meshtastic** en vez del de Arduino. Por fuera tiene los mismos pines que la [variante CH32V203](../../rev-D/D/README.md); el chip USB es un **STM32C071G8U6**.

- **Módulo**: E73-2G4M54LP(15) (antena PCB) o E73-2G4M08S1FX (conector IPEX). Mismos 40 pads.
- **Estado**: diseñada y revisada con ERC/DRC. **No fabricada ni probada.**
- **Firmware del nRF**: la variante de [Meshtastic y Jentastic](../../firmware/README.md) compila, sin probar.
- **Firmware del STM32**: [escrito](firmware/README.md) y probado en un simulador, no en una placa.

## Pinout (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

| Izquierda | Función | nRF54L15 | | Derecha | Función | nRF54L15 |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | Batería +, igual que B+ | |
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

## Programación

- **STM32**: con la memoria vacía arranca en DFU por USB y se graba con STM32CubeProgrammer ([pasos](firmware/README.md#grabarlo)). Si reinicias sin haberlo grabado, desconecta batería y USB antes de reintentar. Los pads `SD`, `BT` y `RS` de la cara inferior son SWDIO, BOOT0 y NRST.
- **nRF54L15**: por USB, con el STM32 ya grabado, o con una sonda externa en los pads `DIO` y `CLK`.

## Alimentación

- Batería LiPo de una celda en **B+** (encima de RAW) y **B-** (encima de 006). **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `470mA` (JP1, cara inferior) sube a unos 470 mA, solo para baterías de 500 mAh o más y con un puerto USB de 1 A o más. Si el cargador se calienta, él mismo baja la corriente.
- RAW y B+ son el mismo punto: conecta la batería a uno de los dos, nunca 5 V. Solo carga desde el USB.

## Fabricación

Igual que la [variante CH32V203](../../rev-D/D/README.md#fabricación), con los archivos de esta carpeta: `fabricacion/gerbers.zip`, `BOM.csv` y `CPL.csv`. Lee también su lista de [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir).

En EasyEDA Pro, abre [`easyeda/PM-nRF54-C.2.epro2`](easyeda/PM-nRF54-C.2.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)). También puedes importar `easyeda/importar-en-easyeda.zip` (formato KiCad 9) y comprueba que las referencias LCSC coinciden con `fabricacion/BOM.csv`. EasyEDA pierde algunas al importar. También dibuja los textos de la serigrafía más pequeños: aumenta su tamaño un 30 %.
