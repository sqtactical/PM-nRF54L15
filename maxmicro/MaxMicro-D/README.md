[← MaxMicro](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# MaxMicro rev D: nRF54L15 y CH32V203

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.1.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../MaxMicro-D-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

Es la [rev D](../../rev-D/D/README.md) con un **cargador conmutado de hasta 2 A** en la cara inferior. Mide lo mismo y tiene los mismos 24 pines.

- **Carga**: 0,5 A de fábrica, 1 A o 2 A uniendo un puente.
- **Firmware**: el mismo que el de la rev D, porque no cambia ningún pin.
- **Piezas**: 41, montadas **por las dos caras**. La inferior ya no es plana: sobresale entre 1 y 1,5 mm.
- **Estado**: pasa ERC y DRC sin errores. **No fabricada ni probada.**

## Elegir la corriente

Los puentes están en la cara inferior. Se unen con una gota de estaño.

| Corriente | Puente | Batería mínima | Cargador USB |
|---|---|---|---|
| **0,5 A** (de fábrica) | Ninguno | 500 mAh | 5 V, 1 A |
| **1 A** | `1A` | 1000 mAh | 5 V, 2 A |
| **2 A** | `2A` | 2000 mAh | 5 V, 3 A |

Si unes los dos, manda el de 2 A. Comprueba siempre la corriente de carga que admite tu batería.

> [!WARNING]
> - La placa **no mide la temperatura de la batería**. No la cargues a 0 °C o menos, ni la dejes cargando a 2 A sin vigilar.
> - **No hay protección contra polaridad inversa.** Usa una LiPo de una celda con protección.
> - A 2 A la placa se calienta: se pierde alrededor de 1 W. No la metas en una caja sin ventilar.

## Cómo funciona

- **Cargador**: ETA6003, conmutado a 3 MHz, hasta 4,2 V. Si el puerto USB no da suficiente, baja la corriente solo.
- **LED rojo**: indica el estado de la carga.
- **Con batería y sin USB**, la placa se alimenta por un diodo, como en la rev D.
- **RAW** está unido a B+: conecta la batería a uno de los dos, nunca 5 V.
- **Ruido**: el cargador solo conmuta con el USB conectado. Está en el lado del USB, lejos de la antena, pero no se ha medido cuánto afecta a la radio.

El camino de 2 A está calculado sobre el cobre de la placa: menos de 10 mΩ por tramo y 0,7 A como mucho por vía. Son cálculos, no medidas.

## El oscilador del USB

El reloj interno del CH32V203 no cumple la precisión que pide el USB. Esta placa lleva por debajo un oscilador de 8 MHz (Y1), que solo se enciende con el USB conectado.

El DAPLink oficial no lo usa. Para aprovecharlo, graba en el CH32 [`DAPLink-MaxMicro-D-Y1.bin`](firmware/DAPLink-MaxMicro-D-Y1.bin) en lugar de `DAPLink.bin`; el resto del proceso es [el de la rev D](../../rev-D/D/README.md#programación). Si Y1 no arranca, el programa usa el reloj interno, como el oficial.

**Solo está probado en simulador**, no en una placa. Si falla, graba el oficial. Cómo está hecho: [firmware](firmware/README.md).

## Pinout

![Pinout](docs/pinout.png)

La programación y los pads de prueba son como en la [rev D](../../rev-D/D/README.md).

## Fabricarla

Usa `fabricacion/gerbers.zip`, `BOM.csv` y `CPL.csv`: 4 capas, 1,6 mm, cobre exterior de 1 oz.

- Pide el montaje **por las dos caras**.
- Revisa en la previsualización el giro del cargador **U4**. No pude contrastarlo con la huella de LCSC.
- Comprueba el giro y las patas de **Y1** con su hoja de datos: 1 y 4 a 3,3 V, 2 a masa, 3 salida.
- Lee también las [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir).

En EasyEDA Pro, abre [`easyeda/PM-nRF54-MaxMicro-D.epro2`](easyeda/PM-nRF54-MaxMicro-D.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)). También puedes importar `easyeda/importar-en-easyeda.zip`.

## Regenerar

Ejecuta `tools\build_sch.ps1` y después `tools\check.ps1`. El bloque del cargador está en `tools/design.py`: `POURS`, `CHGV` y `FIXB`.
