[← Rev E](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# Pro Micro nRF54LM20A sin cargador (rev E-NC)

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.0.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../E-NC-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

Es la [variante nRF54LM20A](../E/README.md) **sin el cargador de batería**, para nodos que se alimentan por USB, o que cargan la batería por fuera. Se montan 21 piezas en vez de 27.

- **Igual que la original**: pines, módulo, pistas de señal y USB. El firmware será el mismo para las dos.
- **Fuera**: el cargador MCP73831 (U4), sus resistencias (R5, R10), el LED de carga (LED2, R7), C4 y el puente `470mA` (JP1).
- **Estado**: pasa ERC y DRC sin errores. **No fabricada ni probada.**

## Alimentación

- **USB**: 5 V por el conector USB-C.
- **RAW**: unido a B+, es la batería.
- **Batería**: B+ y B- siguen ahí y alimentan la placa a través de un diodo, pero **el USB no la carga**. Usa una LiPo de una celda con protección y cárgala por separado.

> [!WARNING]
> No hay protección contra polaridad inversa ni corte por batería baja en la placa.

## Archivos

- `fabricacion/`: gerbers, BOM, CPL y esquema en PDF.
- [`easyeda/PM-nRF54-E-NC.epro2`](easyeda/PM-nRF54-E-NC.epro2): proyecto nativo de EasyEDA Pro.
- `easyeda/importar-en-easyeda.zip`: para EasyEDA Pro.
- `hardware/`: proyecto de KiCad 10.

El pinout, la programación y las [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir) son los de la [placa original](../E/README.md).

## Regenerar

Ejecuta `tools\build_sch.ps1` y después `tools\check.ps1`. Las pistas de `tools/route_out.json` son las de la original, sin las que iban al cargador (`tools/podar.py`).
