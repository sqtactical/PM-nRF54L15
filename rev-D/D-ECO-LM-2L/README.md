[← Rev D](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# D-ECO-LM-2L

La [**D-ECO**](../D-ECO/README.md) con un **LM66200** en lugar de los dos diodos que eligen entre USB y batería. 2 capas, experimental. Mismos pines y mismo firmware. **Sin fabricar ni probar.**

| | D-ECO | D-ECO-LM-2L |
|---|---|---|
| Paso de USB o batería | Diodos D1 y D2: pierden unos 0,3 V | LM66200 (U8): 40 mΩ, unos 4 mV a 100 mA |
| Con la batería baja | Se apaga antes | Aprovecha más carga |
| Consumo propio | La fuga de los diodos | 1,3 µA típicos, 3,7 µA máximo hasta 85 °C |
| Tensión máxima de USB | 5,5 V, por el regulador | 5,5 V |
| Piezas no básicas | 5 | 6, si JLCPCB cobra suplemento por el LM66200 (C3235556). Compruébalo al pedir |

El LM66200 deja pasar siempre la tensión más alta. No protege contra la polaridad inversa de la batería.

[Qué se pierde con 2 capas](../../VERSIONES.md#versiones-de-2-capas). Si dudas, fabrica la [de 4 capas](../D-ECO-LM/README.md).

- `fabricacion/`: gerbers, BOM, CPL y esquema en PDF. No los mezcles con los de otras placas.
- `hardware/`: proyecto de KiCad 10.
- `easyeda/`: proyecto nativo de EasyEDA Pro, [PM-nRF54-D-ECO-LM-2L.epro2](easyeda/PM-nRF54-D-ECO-LM-2L.epro2), y un zip para importar el de KiCad.

Al pedirla, revisa en la previsualización el giro de U2 a U8, Q1, J1, LED1 y LED2. Para lo demás, incluido soldar el módulo, mira la [página de la D-ECO](../D-ECO/README.md#pedirla).
