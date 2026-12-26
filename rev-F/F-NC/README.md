[← Rev F](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# Pro Micro nRF54LM20A chip desnudo, sin cargador (rev F-NC)

![Las dos caras de la placa](docs/caras.png)

> [!IMPORTANT]
> **Versión 2.0.** RAW es la batería, unido a B+, como en el Pro Micro original. Si necesitas una salida de 5 V ahí, fabrica la [versión `-5V`](../F-NC-5V/). En las placas v1.0 (sin número en la serigrafía) **no conectes nunca una batería a RAW**: [por qué](../../VERSIONES.md).

Es la [placa con el chip desnudo](../F/README.md) **sin el cargador de batería**, para nodos que se alimentan por USB, o que cargan la batería por fuera. Se montan 42 piezas en vez de 48.

- **Igual que la original**: pines, chip, RF, antena y USB. El firmware será el mismo para las dos.
- **Fuera**: el cargador MCP73831 (U4), sus resistencias (R5, R10), el LED de carga (LED2, R7), C4 y el puente `470mA` (JP1).
- **Estado**: pasa ERC y DRC sin errores. **No fabricada ni probada.**

> [!CAUTION]
> La radio Bluetooth está **sin ajustar**. Lee el [aviso de RF](../F/README.md) antes de fabricarla.

## Alimentación

- **USB**: 5 V por el conector USB-C.
- **RAW**: unido a B+, es la batería.
- **Batería**: B+ y B- siguen ahí y alimentan la placa a través de un diodo, pero **el USB no la carga**. Usa una LiPo de una celda con protección y cárgala por separado.

> [!WARNING]
> No hay protección contra polaridad inversa ni corte por batería baja en la placa.

## Archivos

- `fabricacion/`: gerbers, BOM, CPL y esquema en PDF.
- [`easyeda/PM-nRF54-F-NC.epro2`](easyeda/PM-nRF54-F-NC.epro2): proyecto nativo de EasyEDA Pro.
- `easyeda/importar-en-easyeda.zip`: para EasyEDA Pro. Si lo descargaste antes del 26/12/2026 a las 19:00, bájalo otra vez: el conector de antena J5 salía desplazado 0,47 mm. Los gerbers siempre han estado bien.
- `hardware/`: proyecto de KiCad 10.

El pinout, la programación y las [comprobaciones antes de pedir](../../rev-D/D/README.md#comprobar-antes-de-pedir) son los de la [placa original](../F/README.md).

## Regenerar

Ejecuta `tools\build_sch.ps1` y después `tools\check.ps1`. Las pistas de `tools/route_out.json` son las de la original, sin las que iban al cargador (`tools/podar.py`).
