[← Volver al inicio](README.md) · [🇬🇧 English](VERSIONS.en.md)

# Versiones

## ¿Tienes una placa v1.0?

**Lo es si su serigrafía dice solo `rev D`, `rev E`…, sin número de versión.**

> [!CAUTION]
> En la v1.0, el pin RAW saca unos 4,7 V con el USB conectado. En un Pro Micro nRF52840 ese pin es la batería. Si tu placa base conecta ahí la batería, **la v1.0 la sobrecargaría, con riesgo de incendio**.

Puedes usar una v1.0 así:

1. **No la pinches en una placa base que lleve la batería a RAW**, salvo que dejes ese pin sin soldar.
2. Conecta la batería solo a **B+ y B-**.

En la rev G v1.0 vale lo mismo: el pad `RAW` no es para la batería.

## Cómo se leen los nombres

`MaxMicro D-5V v2.0`, `D-NC v2.0`, `C.2-NC-5V v2.0`…

| Parte | Significa |
|---|---|
| `MaxMicro` | Cargador de hasta 2 A por debajo |
| `D`, `C.2`, `E`, `F`, `G` | El diseño: qué chips lleva |
| `-NC` | Sin cargador de batería |
| `-5V` | El pin RAW saca 5 V. Sin esto, RAW es la batería |
| `-2L` | Placa de 2 capas en vez de 4 |
| `-ECO` | Pensada para el montaje económico de JLCPCB. La [D-ECO](rev-D/D-ECO/) es de 4 capas, con versión `-2L`, y la [C.2-ECO](rev-C.2/C.2-ECO/) y la [E-ECO](rev-E/E-ECO/), de 2 |
| `-LM` | Usa un LM66200 en vez de dos diodos para elegir entre USB y batería |
| `v2.0` | La versión |

En la versión, el **primer número** sube cuando cambia lo que hace algún pin: no des por hecho que puedes sustituir una por otra. El **segundo** sube con arreglos que no cambian los pines.

El nombre completo está en la cara inferior de cada placa. Al preguntar o avisar de un fallo, cópialo tal cual.

## Normal o `-5V`

| | Normal | `-5V` |
|---|---|---|
| El pin junto a B+ | `RAW`, unido a B+ | `5V` |
| Con USB | Tensión de la batería | Unos 4,7 V |
| Solo con batería | Tensión de la batería | La de la batería menos unos 0,35 V |
| Batería en ese pin | Sí | **Nunca** |
| 5 V en ese pin | **Nunca** | Sí, 5,5 V como máximo. No carga la batería |
| Reemplaza a un Pro Micro nRF52840 | Sí | No |

Las dos llevan las mismas piezas y el mismo firmware. La rev G solo existe con la salida de 5 V, porque ya tiene B+ y B- al lado y no se pincha en un zócalo.

## Versiones de 2 capas

Mismas piezas, pines y firmware que la versión normal, en una placa de 2 capas, más barata de fabricar. **Experimentales: sin fabricar ni probar.** No hay `-5V` de 2 capas.

| Placa | Ten en cuenta |
|---|---|
| [**D-NC-2L**](rev-D/D-NC-2L/) | USB a 12 Mbit/s: poco sensible al trazado |
| [**D-ECO-2L**](rev-D/D-ECO-2L/) y [**D-ECO-LM-2L**](rev-D/D-ECO-LM-2L/) | USB a 12 Mbit/s: poco sensible al trazado |
| [**C.2-2L**](rev-C.2/C.2-2L/) | USB a 12 Mbit/s: poco sensible al trazado |
| [**C.2-NC-2L**](rev-C.2/C.2-NC-2L/) | USB a 12 Mbit/s: poco sensible al trazado |
| [**E-2L**](rev-E/E-2L/) | USB a 480 Mbit/s: **puede fallar** |
| [**E-NC-2L**](rev-E/E-NC-2L/) | USB a 480 Mbit/s: **puede fallar** |
| [**E-ECO**](rev-E/E-ECO/) | USB a 480 Mbit/s: **puede fallar**, aunque tiene más masa debajo que la E-2L. Lleva otras piezas |

Al perder las dos capas interiores, la masa queda cortada por las pistas. Puede haber más ruido y algo menos de alcance de radio que con 4 capas. En la E, además, las líneas USB miden unos 30 mm y solo la mitad va sobre masa. **Si dudas, fabrica la de 4 capas.**

La D normal y la G no caben en 2 capas con las piezas donde están. En la F y las MaxMicro no se ha intentado: necesitan las capas interiores para la antena o para la corriente de carga.

## Cambios

### E-ECO v1.0 (sin fabricar ni probar)

Placa nueva: la E en 2 capas, para el montaje económico, con USB apoyado encima. Su RAW es la batería. Su v1.0 **no tiene** el fallo de las demás v1.0.

### D-ECO-LM y C.2-ECO-LM v1.0 (sin fabricar ni probar)

Placas nuevas: las económicas con un LM66200 en lugar de los dos diodos. La D-ECO-LM también tiene versión de 2 capas.

### Resistencia del LED blanco, 26/12/2026

En la D-ECO, la D-ECO-2L y la C.2-ECO, R6 pasa de 330 Ω a **10 kΩ**: con 330 Ω el LED brillaría demasiado y gastaría de más. Solo cambia la BOM; los gerbers son los mismos. Si ya las has pedido, funcionan igual.

### D-ECO v1.0 (sin fabricar ni probar)

Placa nueva: la D en 4 capas, con piezas básicas y USB apoyado encima. Su RAW es la batería. Su v1.0 **no tiene** el fallo de las demás v1.0. También hay una versión de 2 capas, la D-ECO-2L.

### C.2-ECO v1.0 (sin fabricar ni probar)

Placa nueva: la C.2 en 2 capas, con piezas básicas y USB apoyado encima. Su RAW es la batería. Su v1.0 **no tiene** el fallo de las demás v1.0.

### v2.1, solo MaxMicro (sin fabricar ni probar)

- **La carga de 0,5 A queda asegurada**: la resistencia que la selecciona (R24) baja de 100 kΩ a 10 kΩ.
- Condensador nuevo (C23) a 3 mm del cargador, que antes tenía los suyos a 7 mm o más.
- **Menos pico de tensión al enchufar el USB**: C1 pasa a 22 µF y lleva en serie una resistencia de 0,47 Ω (R25). Según el cálculo, un cable de 1 m ya encendido daba más de 7 V y ahora da unos 5,6 V.
- MaxMicro D: condensador en la entrada del regulador del CH32 (C24).
- MaxMicro D: **oscilador de 8 MHz para el USB** (Y1), por debajo. Para que sirva hay que grabar [nuestro DAPLink](maxmicro/MaxMicro-D/README.md#el-oscilador-del-usb), probado solo en simulador.
- MaxMicro E: condensador junto a la alimentación del módulo (C24).
- LED verde más brillante.

Los pines no cambian respecto a la v2.0.

### v2.0 (sin fabricar ni probar)

- **RAW es la batería**, como en el Pro Micro nRF52840. Nueva versión `-5V` para quien quiera la salida de 5 V.
- Rev G: el pad `RAW` pasa a llamarse `5V`. Su conexión no cambia.
- Resistencias CC del USB-C giradas para acortar su conexión, y líneas USB rehechas para que pasen por la protección contra descargas. No afecta a las MaxMicro.
- El nombre completo y la versión, en la serigrafía.

**Fallos conocidos, aún sin corregir:**

| Fallo | Placas |
|---|---|
| El CH32V203 no lleva cristal, y su reloj interno no cumple la precisión que pide el USB | D, D-NC, D-ECO y G. La MaxMicro D v2.1 ya lleva un oscilador |
| El módulo ME54BS13 no tiene un condensador junto a su alimentación | E, E-NC y E-ECO. Corregido en la MaxMicro E v2.1 |
| Los 5 V del USB pueden dar un pico de más de 6 V al enchufar un cable USB-A ya encendido. Con un cargador USB-C a C no ocurre | Todas. Reducido en las MaxMicro v2.1, aunque con un cable corto y bueno aún rondaría los 6 V |
| La selección de 0,5 A podría no leerse bien y cargar a 2 A sin unir ningún puente. Mide la corriente antes de usar una batería pequeña | Las MaxMicro v2.0. Corregido en la v2.1 |
| La zona libre de la antena cerámica es menor que la recomendada | F, F-NC y MaxMicro F |

### v1.0 (25/12/2026)

Primera publicación, sin número en la serigrafía. **No la fabriques.**

## Regenerar una `-5V`

```powershell
powershell -ExecutionPolicy Bypass -File tools\variante-5v.ps1 D
```

Rehace `rev-D/D-5V/` a partir de los archivos de `rev-D/D/`. Vale cualquier nombre de placa que tenga `-5V`, por ejemplo `MaxMicro-D`. Las pistas propias están en `tools/route_5v.json`, dentro de la placa normal.
