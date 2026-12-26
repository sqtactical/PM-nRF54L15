[← Rev G](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# PM-nRF54L15 · nodo con LR2021 (rev G)

![Las dos caras de la placa](docs/caras.png)

La [rev D](../../rev-D/D/README.md) convertida en un nodo LoRa completo: el mismo nRF54L15 con CH32V203 y cargador, y un módulo **Ebyte E80-900M2212S (LR2021)** soldado por debajo. Placa de 18 × 33 mm, 4 capas.

- **Sin agujeros**: los pads de la cara superior son para soldar cables. **No se puede pinchar en una placa base de Pro Micro.**
- **Radio**: LR2021, 868/915 MHz a 22 dBm y 2,4 GHz a 12 dBm. Cada banda tiene su conector IPEX-1, junto al USB.
- **Bluetooth**: módulo E73, igual que en la rev D, con la antena en el borde opuesto al USB.
- **Batería**: la placa lleva su propio divisor para medirla.
- **Estado**: diseñada y revisada con ERC/DRC. **No fabricada ni probada.** El [firmware](../../firmware/README.md) compila, también sin probar.

> [!CAUTION]
> Conecta la antena de la banda que uses **antes de encender**. Emitir sin antena puede dañar la radio.

## Pads (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

| Izquierda | Función | nRF54L15 | | Derecha | Función |
|---|---|---|---|---|---|
| B- | Batería, negativo | | | B+ | Batería, positivo |
| RX2 | Serial2 RX | P1.05 | | 5V | Salida: unos 4,7 V con USB, o la batería menos 0,35 V |
| TX2 | Serial2 TX | P1.06 | | GND | |
| GND | | | | RST | Reset del nRF |
| GND | | | | 3V3 | Salida de 3,3 V |
| 470 | Puente: carga a 470 mA | | | GND | |
| GTX | GPS TX (sale del micro) | P1.07 | | 3V3 | Salida de 3,3 V |
| GRX | GPS RX (entra al micro) | P1.08 | | DIO | SWDIO del nRF |
| GEN | GPS EN | P2.08 | | CLK | SWCLK del nRF |
| BTN | Botón, a GND | P0.01 | | BOOT | Puente: grabar el CH32 |
| SCL | I2C | P0.04 | | | |
| SDA | I2C | P0.03 | | | |
| IO | Libre | P0.00 | | | |

Los pads miden 1,8 × 1,5 mm y conservan el paso de 2,54 mm. Lógica de 3,3 V: ningún pin admite 5 V, y el pad `5V` admite 5,5 V como máximo. **No conectes la batería a `5V`**: va en B+. En las placas v1.0 ese pad pone `RAW` ([versiones](../../VERSIONES.md)).

## Conexión interna de la radio

Usa los mismos pines del nRF54L15 que la rev D:

| E80 | Pata | nRF54L15 |
|---|---|---|
| MISO | 3 | P2.04 |
| MOSI | 4 | P2.02 |
| SCK | 5 | P2.01 |
| NSS | 6 | P1.10 |
| BUSY | 7 | P1.12 |
| NRESET | 21 | P2.07 |
| DIO9 (interrupción) | 22 | P1.09 |

La batería se lee en P1.13, con un divisor 1:2. El resto de los DIO del E80 y sus dos patas de antena quedan al aire.

## Firmware

Entorno `promicro_nrf54l15_e80`, para Meshtastic y Jentastic. Los pasos están en [firmware](../../firmware/README.md). **No uses el de la rev D**: configura la radio y la batería de otra forma.

La primera grabación es [igual que en la rev D](../../rev-D/D/README.md#programación), con el puente `BOOT` en la cara superior.

## Alimentación

- La misma que la [rev D](../../rev-D/D/README.md#alimentación): carga a 100 mA, o a unos 470 mA con el puente `470`.
- La radio pide unos 114 mA al emitir a 915 MHz, según Ebyte. El regulador da 500 mA para toda la placa.

## Fabricación

- `fabricacion/gerbers.zip`: 4 capas, 1,6 mm, pista/separación mínima 0,15/0,13 mm, vía 0,3/0,5 mm.
- **Montaje por las dos caras**: abajo solo va el E80. JLCPCB lo tiene como C55338904, pero **sin existencias** y con un pedido mínimo de 441 (25/12/2026). Para pocas placas, encarga el montaje sin el E80 (`U8`), compra el módulo aparte y suéldalo tú.
- El E80 tiene 9 pads de masa por debajo que no se alcanzan con soldador. Para soldarlos hace falta horno, placa caliente o aire. Si lo montas a mano solo por los bordes, la masa llega por sus 8 patas GND.
- El módulo E73 hay que pedirlo antes con «Pre-order» en JLCPCB.
- Revisa las rotaciones en la previsualización, sobre todo la del E80.

## Comprobar antes de pedir

1. **Conmutador de antena del E80.** El manual de Ebyte no lo menciona y las fuentes públicas no coinciden. El firmware usa la [tabla de Jentastic](https://github.com/derpyspike/jentastic/tree/main/variants/esp32s3/cutretech-esp32s3-e80-lr2021) para este módulo. Si la radio transmite u oye mal, empieza por ahí.
2. **Huella del E80.** Sale del [plano del manual](https://www.cdebyte.com/products/E80-900M2212S%28LR2021%29/4), con los pads laterales recortados para caber en 18 mm. Imprímela a escala 1:1 y compárala con el módulo.
3. **Altura.** El E80 sobresale unos 3 mm por debajo.
4. **Conector USB**: los mismos avisos que en la [rev D](../../rev-D/D/README.md#comprobar-antes-de-pedir).
5. **Las antenas de 2,4 GHz**: la del Bluetooth y la del E80 comparten banda. Sepáralas todo lo que puedas.

## Regenerar

```powershell
powershell -ExecutionPolicy Bypass -File tools\build_sch.ps1
powershell -ExecutionPolicy Bypass -File tools\check.ps1
powershell -ExecutionPolicy Bypass -File tools\export.ps1
```

Usa las pistas guardadas en `tools/route_out.json` y rehace el `.kicad_pcb`: no lo ejecutes si has editado la placa a mano.

## EasyEDA

En EasyEDA Pro, abre [`easyeda/PM-nRF54-G.epro2`](easyeda/PM-nRF54-G.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)). También puedes importar `easyeda/importar-en-easyeda.zip` (formato KiCad 9) y comprueba que las referencias LCSC coinciden con `fabricacion/BOM.csv`.
