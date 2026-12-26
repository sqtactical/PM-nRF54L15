[← Rev E](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# Pro Micro nRF54LM20A (rev E)

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.0.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../E-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

La misma placa, con el **nRF54LM20A** (el nombre comercial del nRF54L20). Este chip **tiene USB propio**, así que desaparece el segundo chip. El módulo es el [Minew ME54BS13](https://en.minewsemi.com/bluetooth-module/nrf54lm20a-me54bs13) en vez del Ebyte.

- **Pines**: los mismos 24 por fuera que las rev C.2 y D. Por dentro cambian todos.
- **Memoria**: 2 MB de flash y 512 KB de RAM.
- **Antena**: la del módulo, que sobresale 4,2 mm por debajo de la placa. No hay versión con conector IPEX.
- **Estado**: pasa ERC y DRC sin errores. **No fabricada ni probada.**
- **Firmware**: [Meshtastic y Jentastic](../../firmware/README.md#nrf54lm20a-rev-e-y-f) **compilan, sin probar**. El de las otras variantes no sirve.

Hay también una [versión sin cargador](../E-NC/README.md).

## Pinout (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

| Izquierda | Función | nRF54LM20A | | Derecha | Función | nRF54LM20A |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.16 | | RAW | Batería +, igual que B+ |  |
| 008 | Serial2 TX | P1.17 | | GND |  |  |
| GND |  |  | | RST | Reset | nRESET |
| GND |  |  | | VCC | **3,3 V** |  |
| 017 | RXEN | P2.00 | | 031 | Batería (ADC) | P1.30 (AIN2) |
| 020 | GPS TX (sale del micro) | P1.19 | | 029 | BUSY | P1.04 |
| 022 | GPS RX (entra al micro) | P1.18 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P1.26 | | 115 | MOSI | P2.02 |
| 100 | Botón | P1.23 | | 113 | CS | P1.00 |
| 011 | SCL | P0.07 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.08 | | 010 | DIO1 | P1.06 |
| 106 | Libre | P1.15 | | 009 | Reset de la radio | P0.01 |

Internos: LED en P2.08 (activo alto) y batería/2 en P1.29 (AIN3).

La radio usa SPIM00, I2C usa TWIM30 y los dos puertos serie salen por P1. DIO1, BUSY y el botón están en P1, que sí admite interrupciones.

## Programación

1. **La primera vez hace falta una sonda SWD** (J-Link, CMSIS-DAP o una placa de desarrollo de Nordic). Un chip virgen no arranca por USB. Conecta `DIO`, `CLK`, GND y VCC; los dos primeros son pads de la cara inferior.
2. Esa primera grabación ya incluye el cargador de arranque. Lo demás va por USB: [pasos](../../firmware/README.md#nrf54lm20a-rev-e-y-f).

El soporte del nRF54LM20 aún no está integrado en Meshtastic. El firmware de esta placa se apoya en una rama en revisión: [#12130](https://github.com/meshtastic/firmware/pull/12130).

## Alimentación

- Batería LiPo de una celda en **B+** y **B-**. **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `470mA` (JP1, cara inferior) sube a unos 470 mA, solo para baterías de 500 mAh o más y con un puerto USB de 1 A o más. Si el cargador se calienta, él mismo baja la corriente.
- RAW y B+ son el mismo punto: conecta la batería a uno de los dos, nunca 5 V. Solo carga desde el USB.

## Fabricación

Usa `fabricacion/gerbers.zip`, `BOM.csv` y `CPL.csv`: 4 capas, 1,6 mm, 27 piezas. Lee también las [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir).

> [!IMPORTANT]
> - **El módulo va sin referencia LCSC en el BOM.** Se vende en la [tienda de Minew](https://store.minewsemi.com/product/bluetooth-modules-nrf54lm20a-me54bs13/) (7 $ el 25/12/2026). Habría que enviárselo al montador o soldarlo aparte.
> - Confirma con Minew que te lo sirven con la **antena integrada**.
> - Los pads laterales del módulo salen 0,45 mm del cuerpo, no los 0,75 mm de la huella de Minew. Si no, tocarían los pines del Pro Micro.
> - Al lado de la pata de 3,3 V no caben condensadores. Se alimenta por el plano interno, con los condensadores encima del módulo.
> - El par USB está calculado para unos 90 Ω con fórmulas aproximadas. Pide **impedancia controlada** o recalcúlalo con las capas de tu fabricante.

En EasyEDA Pro, abre [`easyeda/PM-nRF54-E.epro2`](easyeda/PM-nRF54-E.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)). También puedes importar `easyeda/importar-en-easyeda.zip` (formato KiCad 9).

## Regenerar

Ejecuta `tools\build_sch.ps1` y después `tools\check.ps1`. Para volver a trazar las pistas, `tools\build_pcb.ps1`. El par USB está fijado en `tools/design.py`.
