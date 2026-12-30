[← Rev C.2](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# C.2-ECO-LM

La [**C.2-ECO**](../C.2-ECO/README.md) con un **LM66200** en lugar de los dos diodos que eligen entre USB y batería. 2 capas. Mismos pines y mismo firmware. **Sin fabricar ni probar.**

| | C.2-ECO | C.2-ECO-LM |
|---|---|---|
| Paso de USB o batería | Diodos D1 y D2: pierden unos 0,3 V | LM66200 (U8): 40 mΩ, unos 4 mV a 100 mA |
| Con la batería baja | Se apaga antes | Aprovecha más carga |
| Consumo propio | La fuga de los diodos | 1,3 µA típicos, 3,7 µA máximo hasta 85 °C |
| Tensión máxima de USB | 5,5 V, por el regulador | 5,5 V |
| Piezas no básicas | 4 | 5, si JLCPCB cobra suplemento por el LM66200 (C3235556). Compruébalo al pedir |

El LM66200 deja pasar siempre la tensión más alta. No protege contra la polaridad inversa de la batería.

- `fabricacion/`: gerbers, BOM, CPL y esquema en PDF. No los mezcles con los de otras placas.
- `hardware/`: proyecto de KiCad 10.
- `easyeda/`: proyecto nativo de EasyEDA Pro, [PM-nRF54-C.2-ECO-LM.epro2](easyeda/PM-nRF54-C.2-ECO-LM.epro2), y un zip para importar el de KiCad.

Al pedirla, revisa en la previsualización el giro de U2 a U5, U8, J1, LED1 y LED2. Para lo demás, incluido soldar el módulo, mira la [página de la C.2-ECO](../C.2-ECO/README.md#pedirla).
