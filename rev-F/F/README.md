[← Rev F](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# Pro Micro nRF54LM20A, chip desnudo (rev F)

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.0.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../F-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

El **nRF54LM20A** (nRF54L20) soldado directamente en la placa, **sin módulo**. Lleva USB propio, los dos cristales, la red de RF, una antena cerámica y un conector IPEX. Nada sobresale por debajo: mide 18 × 33 mm.

- **Chip**: nRF54LM20A-QGAA, QFN52 de 6 × 6 mm.
- **Pines**: los mismos 24 por fuera que el resto de variantes.
- **Estado**: pasa ERC y DRC sin errores. **No fabricada ni probada.**
- **Firmware**: [Meshtastic y Jentastic](../../firmware/README.md#nrf54lm20a-rev-e-y-f) **compilan, sin probar**. El de las otras variantes no sirve.

> [!CAUTION]
> **La radio Bluetooth de esta placa está sin ajustar.** Nordic aún no publica el circuito de RF para el encapsulado QFN52 ([respuesta de Nordic](https://devzone.nordicsemi.com/f/nordic-q-a/128973/nrf54lm20x-qfn-package-reference-design/570388)). Los valores son los del CSP98, el otro encapsulado del mismo chip, y son solo un punto de partida. Hay que medir y ajustar la red y la antena con un analizador de redes. Tampoco tiene certificación de radio, como sí puede tener un módulo.
>
> Si no puedes medir RF, usa la [rev E](../../rev-E/E/README.md), con módulo.

Hay también una [versión sin cargador](../F-NC/README.md).

## Pinout (USB arriba, componentes a la vista)

![Pinout](docs/pinout.png)

| Izquierda | Función | nRF54LM20A | | Derecha | Función | nRF54LM20A |
|---|---|---|---|---|---|---|
| 006 | Serial2 RX | P1.05 | | RAW | Batería +, igual que B+ |  |
| 008 | Serial2 TX | P1.04 | | GND |  |  |
| GND |  |  | | RST | Reset | nRESET |
| GND |  |  | | VCC | **3,3 V** |  |
| 017 | RXEN | P1.02 | | 031 | Batería (ADC) | P1.03 (AIN7) |
| 020 | GPS TX (sale del micro) | P1.07 | | 029 | BUSY | P1.31 |
| 022 | GPS RX (entra al micro) | P1.08 | | 002 | MISO | P2.04 |
| 024 | GPS EN | P1.09 | | 115 | MOSI | P2.02 |
| 100 | Botón | P0.06 | | 113 | CS | P1.30 |
| 011 | SCL | P0.07 | | 111 | SCK | P2.01 |
| 104 | SDA | P0.08 | | 010 | DIO1 | P1.29 |
| 106 | Libre | P0.04 | | 009 | Reset de la radio | P2.03 |

Internos: LED en P0.03 (activo alto) y batería/2 en P1.00 (AIN0).

**RXEN usa P1.02, que también es un pin de NFC.** El firmware tiene que configurarlo como GPIO.

## RF y antena

| Pieza | Valor inicial | Para qué |
|---|---|---|
| L2, C16, L3, C17, L4 | 3,6 nH · 1,2 pF · 4,7 nH · 1,5 pF · 3,3 nH | Adaptación y filtro, valores de Nordic para CSP98 |
| R13, R14 | 0 Ω · sin montar | Eligen la salida: antena cerámica o IPEX |
| C19 | sin montar | Hueco para ajustar la antena cerámica |
| L5, C15 | 1,0 nH · 1,0 pF | Alimentación de la etapa de RF |
| AE1 | Johanson 2450AT18A100E | Antena cerámica de 2,4 GHz |
| J5 | Hirose U.FL-R-SMT-1 | Conector IPEX para antena externa |

### Elegir antena cerámica o IPEX

Vienen montadas las dos. Se elige con una sola resistencia de 0 Ω (0402), que se puede cambiar a mano:

| Salida | R13 | R14 |
|---|---|---|
| **Antena cerámica** (de fábrica) | 0 Ω | vacía |
| **IPEX** | vacía | 0 Ω |

No montes las dos a la vez. Para pedir la placa ya con IPEX, cambia R13 por R14 en `BOM.csv` y sustituye la línea de R13 de `CPL.csv` por esta:

```
"R14","110.220000","-88.130000","Top","0.000000"
```

### Colocación

Sigue el reparto del Pro Micro nRF52840: USB arriba, alimentación debajo, chip en el centro y antena en el borde inferior. El cristal de 32 MHz queda en el lado contrario al punto de alimentación de la antena, a unos 7 mm.

La zona de la antena, abajo a la izquierda, no lleva cobre en ninguna capa salvo su propia pista. No pongas metal, batería ni pantalla encima.

## Programación

1. **La primera vez hace falta una sonda SWD** (J-Link, CMSIS-DAP o una placa de desarrollo de Nordic), en los pads `DIO` y `CLK` de la cara inferior, más GND y VCC.
2. Esa primera grabación ya incluye el cargador de arranque. Lo demás va por USB: [pasos](../../firmware/README.md#nrf54lm20a-rev-e-y-f).

## Alimentación

- Batería LiPo de una celda en **B+** y **B-**. **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `470mA` (JP1, cara inferior) sube a unos 470 mA, solo para baterías de 500 mAh o más y con un puerto USB de 1 A o más. Si el cargador se calienta, él mismo baja la corriente.
- RAW y B+ son el mismo punto: conecta la batería a uno de los dos, nunca 5 V. Solo carga desde el USB.

## Fabricación

Usa `fabricacion/gerbers.zip`, `BOM.csv` y `CPL.csv`: 4 capas, 1,6 mm, 48 piezas. Lee también las [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir).

- **El nRF54LM20A-QGAA va sin referencia LCSC**: no lo encontré en su catálogo el 25/12/2026. Lo venden DigiKey, Farnell y TME; en DigiKey costaba 5,37 $ la unidad.
- Lleva piezas **0201** y un QFN de paso 0,4 mm. No es una placa para soldar a mano.
- El par USB (90 Ω) y la línea de antena (50 Ω) están calculados con fórmulas aproximadas. Pide **impedancia controlada** o recalcúlalos con las capas de tu fabricante.

En EasyEDA Pro, abre [`easyeda/PM-nRF54-F.epro2`](easyeda/PM-nRF54-F.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)). También puedes importar `easyeda/importar-en-easyeda.zip` (formato KiCad 9).

Si lo descargaste antes del 26/12/2026 a las 19:00, bájalo otra vez: el conector de antena J5 salía desplazado 0,47 mm. Los gerbers siempre han estado bien.

## Regenerar

Ejecuta `tools\build_sch.ps1` y después `tools\check.ps1`. Para volver a trazar las pistas, `tools\build_pcb.ps1`. El par USB y la línea de antena están fijados en `tools/design.py`.
