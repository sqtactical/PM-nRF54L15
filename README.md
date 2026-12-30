<div align="center">

**🇪🇸 Español** · [🇬🇧 English](README.en.md)

# 📡 PM‑nRF54L15

**Un Pro Micro nRF52840, pero con nRF54.**<br>
Placas de 18 × 33 mm para nodos Meshtastic, con USB‑C y carga LiPo.<br>
Se pinchan donde iba tu Pro Micro nRF52840.

![Estado](https://img.shields.io/badge/estado-sin%20fabricar%20ni%20probar-orange)
![Meshtastic](https://img.shields.io/badge/Meshtastic-compila,%20sin%20probar-yellow)
![KiCad](https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white)
[![Licencia](https://img.shields.io/badge/licencia-CERN--OHL--S--2.0-blue)](LICENSE)

<img src="docs/hero.png" alt="Rev D, MaxMicro D, rev F y rev G a la misma escala" width="100%">

[Elige placa](#-elige-tu-placa) · [Pinout](#-pinout) · [Fabricarla](#-fabricarla) · [Grabarla](#-grabarla) · [Estado](#-estado) · [Versiones](VERSIONES.md)

</div>

> [!WARNING]
> **Nadie ha fabricado ni probado todavía ninguna de estas placas.** Pasan las comprobaciones de KiCad sin errores, pero tienen [fallos conocidos](VERSIONES.md#cambios). Si pides, empieza por pocas.

> [!CAUTION]
> **¿Pediste placas antes de la v2.0?** Son las que no llevan número de versión en la serigrafía. **No conectes nunca una batería a su pin RAW**: se sobrecargaría, con riesgo de incendio. Usa B+ y B-. [Qué hacer con ellas](VERSIONES.md#tienes-una-placa-v10).

## 🔀 Elige tu placa

| Busco… | Placa |
|---|---|
| Sustituir un Pro Micro nRF52840 sin complicarme | ⭐ [**Rev D**](rev-D/D/) |
| Cargar una batería grande más rápido, hasta 2 A | [**MaxMicro D**](maxmicro/MaxMicro-D/) |
| Que el montaje en JLCPCB salga barato y soldar yo el módulo | [**Rev D-ECO**](rev-D/D-ECO/), [**C.2-ECO**](rev-C.2/C.2-ECO/) o [**E-ECO**](rev-E/E-ECO/) |
| Un nodo completo, con la radio LoRa incluida | [**Rev G**](rev-G/G/). No se pincha en un zócalo de Pro Micro |
| USB nativo, sin un segundo chip | [**Rev E**](rev-E/E/), en módulo, o [**rev F**](rev-F/F/), con el chip desnudo |

**Si dudas, la rev D.** Hay una carpeta por revisión y otra para las MaxMicro. Dentro de cada una hay una carpeta por placa:

| Revisión | Micro | USB | Placas que hay dentro |
|---|---|---|---|
| ⭐ [**Rev D**](rev-D/) | nRF54L15, módulo Ebyte E73 | CH32V203 | [D](rev-D/D/) · [D-5V](rev-D/D-5V/) · [D-NC](rev-D/D-NC/) · [D-NC-2L](rev-D/D-NC-2L/) · [D-NC-5V](rev-D/D-NC-5V/) · [D-ECO](rev-D/D-ECO/) · [D-ECO-2L](rev-D/D-ECO-2L/) · [D-ECO-LM](rev-D/D-ECO-LM/) · [D-ECO-LM-2L](rev-D/D-ECO-LM-2L/) |
| [**Rev C.2**](rev-C.2/) | nRF54L15, módulo Ebyte E73 | STM32C071 | [C.2](rev-C.2/C.2/) · [C.2-2L](rev-C.2/C.2-2L/) · [C.2-5V](rev-C.2/C.2-5V/) · [C.2-NC](rev-C.2/C.2-NC/) · [C.2-NC-2L](rev-C.2/C.2-NC-2L/) · [C.2-NC-5V](rev-C.2/C.2-NC-5V/) · [C.2-ECO](rev-C.2/C.2-ECO/) · [C.2-ECO-LM](rev-C.2/C.2-ECO-LM/) |
| [**Rev E**](rev-E/) | nRF54LM20A, módulo Minew | Nativo | [E](rev-E/E/) · [E-2L](rev-E/E-2L/) · [E-5V](rev-E/E-5V/) · [E-NC](rev-E/E-NC/) · [E-NC-2L](rev-E/E-NC-2L/) · [E-NC-5V](rev-E/E-NC-5V/) · [E-ECO](rev-E/E-ECO/) |
| [**Rev F**](rev-F/) | nRF54LM20A, chip desnudo | Nativo | [F](rev-F/F/) · [F-5V](rev-F/F-5V/) · [F-NC](rev-F/F-NC/) · [F-NC-5V](rev-F/F-NC-5V/) |
| [**Rev G**](rev-G/) | nRF54L15, módulo Ebyte E73, y radio LR2021 | CH32V203 | [G](rev-G/G/) |
| ⚡ [**MaxMicro**](maxmicro/), con carga de hasta 2 A | El de su letra | El de su letra | [MaxMicro-D](maxmicro/MaxMicro-D/) · [MaxMicro-D-5V](maxmicro/MaxMicro-D-5V/) · [MaxMicro-C.2](maxmicro/MaxMicro-C.2/) · [MaxMicro-C.2-5V](maxmicro/MaxMicro-C.2-5V/) · [MaxMicro-E](maxmicro/MaxMicro-E/) · [MaxMicro-E-5V](maxmicro/MaxMicro-E-5V/) · [MaxMicro-F](maxmicro/MaxMicro-F/) · [MaxMicro-F-5V](maxmicro/MaxMicro-F-5V/) |

Cada carpeta lleva el nombre de su placa, el mismo que está escrito en la cara inferior. En las MaxMicro, la letra va junto a la versión. Dentro de cada grupo hay una tabla con la carga, las capas y las piezas de cada una.

La corriente de carga se elige con un puente de estaño; sin tocar nada, es la más baja. Comprueba la que admite tu batería.

### 🔖 Cómo se leen los nombres

La letra es la revisión: qué chips lleva. El resto dice qué cambia respecto a la normal. Dentro de una revisión, todas comparten pines y firmware.

| En el nombre | Qué cambia | En qué revisiones |
|---|---|---|
| *(nada)* | RAW es la batería, como en el Pro Micro nRF52840. **Si dudas, esta** | Todas. En la G, RAW saca 5 V |
| **`-5V`** | RAW saca unos 4,7 V con el USB conectado. No reemplaza a un Pro Micro | C.2, D, E y F |
| **`-NC`** | Sin cargador: el USB no carga la batería | C.2, D, E y F |
| **`-ECO`** | Montaje barato en JLCPCB. El módulo lo sueldas tú | C.2, D y E |
| **`-LM`** | Un LM66200 elige entre USB y batería, en vez de dos diodos: aprovecha más la batería | C.2-ECO y D-ECO |
| **`-2L`** | 2 capas en vez de 4: más barata y experimental. [Léelo antes](VERSIONES.md#versiones-de-2-capas) | C.2, D y E |
| **`MaxMicro`** | Cargador de hasta 2 A por debajo | C.2, D, E y F, en [su propia carpeta](maxmicro/) |

### 💶 Económicas: D-ECO, C.2-ECO y E-ECO

<img src="rev-D/D-ECO/docs/caras.png" alt="Las dos caras de la D-ECO, con el USB apoyado encima" width="65%">

La D, la C.2 y la E adaptadas al montaje económico de JLCPCB. Mismos pines y mismo firmware.

- **El módulo nRF lo sueldas tú**, con aire caliente o placa calefactora: los contactos quedan debajo.
- El montaje tiene unos costes fijos de 19 a 25 $ por pedido, frente a unos 64 $ de las normales. No incluye piezas, placa ni envío.
- El USB va apoyado encima, así que son más altas por ese lado.

| | [**D-ECO**](rev-D/D-ECO/) | [**C.2-ECO**](rev-C.2/C.2-ECO/) | [**E-ECO**](rev-E/E-ECO/) |
|---|---|---|---|
| Módulo nRF | Ebyte E73 | Ebyte E73 | Minew ME54BS13 |
| Capas | 4, o [2 en la `-2L`](rev-D/D-ECO-2L/) | 2 | 2 |
| Piezas con suplemento en JLCPCB | 5 | 4 | 3 |
| Firmware del chip USB | DAPLink, ya existente | Propio, probado solo en simulador | No lleva: USB nativo, a 480 Mbit/s. **En 2 capas puede fallar** |
| Primera grabación | Por USB | Por USB | Con una sonda SWD externa |

### ⚡ [MaxMicro](maxmicro/)

<img src="maxmicro/MaxMicro-D/docs/caras.png" alt="Las dos caras de la MaxMicro D, con el cargador por debajo" width="65%">

Pensadas para **nodos portátiles**: el mismo tamaño y los mismos pines, con un cargador de hasta 2 A en la cara inferior.

- Llevan piezas por las dos caras y sobresalen entre 1 y 1,5 mm por debajo.
- A 2 A necesitan una batería de 2000 mAh o más y un cargador USB de 3 A.
- No miden la temperatura de la batería: no la cargues a 0 °C o menos.
- La MaxMicro D lleva un oscilador para el USB, que necesita [su propio DAPLink](maxmicro/MaxMicro-D/README.md#el-oscilador-del-usb).

### 📻 Rev G: radio incluida

<img src="rev-G/G/docs/caras.png" alt="Las dos caras de la rev G, con el módulo LR2021 por debajo" width="65%">

La rev D con un módulo **Ebyte E80 (LR2021)** soldado por debajo: 868/915 MHz y 2,4 GHz, con un conector IPEX por banda. En vez de agujeros tiene [pads para soldar cables](rev-G/G/README.md#pads-usb-arriba-componentes-a-la-vista). El E80 se compra aparte y falta confirmar cómo conmuta la antena: lee [qué comprobar antes de pedirla](rev-G/G/README.md#comprobar-antes-de-pedir).

<details>
<summary><b>¿D o C.2? El chip USB</b></summary>
<br>

<img src="docs/variantes.png" alt="Las dos variantes, CH32V203 y STM32C071" width="100%">

El nRF54L15 no tiene USB. Un segundo chip hace de programador y de puerto serie:

| | ⭐ **D**: CH32V203 | **C.2**: STM32C071 |
|---|---|---|
| Firmware del chip USB | **Ya existe**: [DAPLink](https://github.com/XIVN1987/DAPLink) | [Propio](rev-C.2/C.2/firmware/README.md), probado solo en simulador |
| Precio del chip¹ | **0,72 $** | 2,91 $ |
| Con batería | **Apagado y aislado del nRF** | Su firmware lo apaga |
| Lectura de batería | Divisor de la placa base | Divisor de la placa base o propio |
| Primera grabación | Con el puente `BOOT` | USB directo |

¹ Precio unitario en JLCPCB el 25/12/2026.

</details>

<details>
<summary><b>¿E o F? Módulo o chip desnudo</b></summary>
<br>

<img src="rev-F/F/docs/caras.png" alt="Las dos caras de la rev F, con el nRF54LM20A desnudo" width="65%">

| | **E**: con módulo | **F**: chip desnudo |
|---|---|---|
| Qué lleva | Minew ME54BS13 | nRF54LM20A-QGAA, antena cerámica o IPEX |
| Radio Bluetooth | La del módulo | **Sin ajustar**: hay que medirla |
| Tamaño | La antena sobresale 4,2 mm | 18 × 33 mm |
| Dónde se compra | Minew; sin existencias en LCSC | DigiKey, Farnell o TME; no está en LCSC |

Su firmware se apoya en soporte del nRF54LM20A que aún no está integrado en Meshtastic, y la primera grabación necesita una sonda SWD externa.

</details>

## 📌 Pinout

<img src="rev-D/D/docs/pinout.png" alt="Pinout de la rev D" width="100%">

El recuadro de color es el nombre en el Pro Micro nRF52840 (`006` = P0.06, `104` = P1.04). Debajo está el pin real del nRF54L15. Las funciones son las de la variante `nrf52_promicro_diy_tcxo` de Meshtastic, la de las placas [fakeTec](https://github.com/sqtactical/FakeTec_2.4G).

Por fuera, todas son iguales menos la [rev G](rev-G/G/README.md). Por dentro cambian algunos pines, así que **cada placa necesita su propia compilación**. Ningún pin de señal admite 5 V.

<details>
<summary><b>Diferencias con un Pro Micro nRF52840</b></summary>

- Faltan los 3 pads centrales (101, 102 y 107). Afecta a la pantalla E‑ink y al encoder de algunas placas.
- VCC está siempre encendido. En el original se puede cortar con P0.13.

</details>

<details>
<summary><b>Pines internos que cambian entre la D y la C.2</b></summary>

| Señal | D | C.2 |
|---|---|---|
| Batería (pin 031) | P1.13 / AIN6 | P1.14 / AIN7 |
| BUSY (pin 029) | P1.12 | P1.13 |
| Consola, TX del nRF | P1.04 | P1.12 |
| Consola, RX del nRF | P1.14 | P1.11 |

Los de las rev E y F están en sus README.

</details>

## 🏭 Fabricarla

Cada placa y cada versión tienen su carpeta `fabricacion/`:

| Archivo | Para qué |
|---|---|
| `gerbers.zip` | La placa: 1,6 mm y 4 capas, o 2 en las `-2L`, la C.2-ECO, la C.2-ECO-LM y la E-ECO |
| `BOM.csv` y `CPL.csv` | El montaje, con referencias LCSC |
| `esquema.pdf` | Ver el esquema sin KiCad |

Antes de pedir:

1. **Consigue el módulo o el chip principal.**
   - D, C.2 y G: reserva el E73 en JLCPCB con «Pre-order». El E80 de la G se compra aparte.
   - D-ECO y C.2-ECO: compra aparte el E73 y [suéldalo tú](rev-D/D-ECO/README.md#soldar-el-módulo). No está en la BOM.
   - E-ECO: lo mismo, con el [módulo Minew](rev-E/E-ECO/README.md#soldar-el-módulo).
   - E y F: compra aparte el módulo Minew o el nRF54LM20A y envíalo al montador.
2. **Revisa las existencias** del resto de la BOM y las rotaciones en la previsualización del montaje.
3. **Imprime la placa a escala 1:1** y compárala con tu módulo y tu Pro Micro.
4. **Prueba el conector USB con una muestra**: su plano recomienda placa de 0,8 mm y aquí se usa 1,6 mm. En las económicas no hace falta: llevan otro conector.

En la rev F, lee antes el [aviso sobre la radio](rev-F/F/README.md). Para EasyEDA Pro, abre el proyecto nativo, `easyeda/PM-nRF54-….epro2`. Las `-LM` y la E-ECO solo llevan el zip para importar. [Qué tener en cuenta](rev-D/D/README.md#easyeda).

## 💾 Grabarla

| Placas | Primera vez | Después |
|---|---|---|
| D, D-ECO, G y MaxMicro D | Por USB: primero el chip CH32V203 y luego el nRF ([pasos](rev-D/D/README.md#programación)) | Puerto serie o Bluetooth |
| C.2, C.2-ECO y MaxMicro C.2 | Por USB: primero [el STM32](rev-C.2/C.2/firmware/README.md#grabarlo) y luego el nRF | Puerto serie o Bluetooth |
| E, E-ECO, F y sus MaxMicro | Con una sonda SWD externa ([pasos](firmware/README.md#nrf54lm20a-rev-e-y-f)) | USB |

El firmware está en [`firmware/`](firmware/README.md): Meshtastic, Jentastic y el cargador de arranque. Los binarios de otras placas nRF54L15 no sirven.

## 🚧 Estado

**Hecho, sin probar en una placa real:** todos los esquemas, placas y archivos de fabricación. El firmware de Meshtastic y Jentastic compila para todas. El del STM32C071 y el DAPLink de la MaxMicro D pasan sus pruebas en un simulador.

**Falta:**

- [ ] Fabricar y probar la primera placa, y el firmware en ella
- [ ] Corregir los [fallos conocidos](VERSIONES.md#cambios)
- [ ] Confirmar los giros de montaje de las económicas en JLCPCB
- [ ] Medir la carga, el calor y el ruido de las MaxMicro
- [ ] Confirmar el conmutador de antena del E80 en la rev G
- [ ] Ajustar la radio de la rev F con un analizador
- [ ] Portar OxiMesh ([plan](firmware/oximesh-plan.md))

¿Montas una o encuentras un fallo? [Abre una incidencia](https://github.com/sqtactical/PM-nRF54L15/issues) con el nombre completo de la placa.

<details>
<summary><b>Cómo funciona por dentro</b></summary>

Las rev D, C.2 y G. En las E y F, el USB va directo al nRF54LM20A. La radio va en la placa base, salvo en la G.

```mermaid
flowchart LR
    USB[USB-C] --> CHIP["Chip USB<br>CH32V203 o STM32C071"]
    CHIP -- SWD --> NRF[nRF54L15]
    CHIP -- Serie --> NRF
    USB --> CHG[Cargador] --> BAT[(LiPo)]
    USB --> REG[Regulador 3,3 V]
    BAT --> REG --> NRF
    NRF -- SPI --> RADIO[Radio LoRa]
    NRF --> GPS[GPS, I2C y botón]
```

</details>

<details>
<summary><b>Carpetas del repositorio</b></summary>

```text
rev-C.2/             nRF54L15 y STM32C071
rev-D/               nRF54L15 y CH32V203
  ├─ D/              La normal
  ├─ D-NC/           Sin cargador
  ├─ D-ECO-2L/       Y así todas: la carpeta es el nombre de la placa
  └─ …
rev-E/               nRF54LM20A en módulo
rev-F/               nRF54LM20A desnudo
rev-G/               nRF54L15 con radio LR2021
maxmicro/            Las MaxMicro de las revisiones C.2, D, E y F
firmware/            Meshtastic, Jentastic y cargador de arranque
tools/               Script para regenerar las -5V

Dentro de cada placa:
  ├─ hardware/       Proyecto de KiCad 10
  ├─ fabricacion/    Gerbers, BOM, CPL y esquema en PDF
  ├─ easyeda/        Proyecto de EasyEDA Pro (.epro2)
  ├─ docs/           Imágenes
  └─ tools/          Scripts que generan el esquema y la placa
                     (las -5V y -2L usan los de su placa normal)
```

</details>

## 📄 Licencia

Copyright © 2026 sqtactical. Este diseño se publica bajo la licencia [CERN-OHL-S-2.0](LICENSE). Los parches de `firmware/` siguen la [licencia de cada proyecto](firmware/README.md#licencia).

Puedes usarlo, fabricarlo, modificarlo y venderlo. Si distribuyes placas o una versión modificada, tienes que publicar el diseño completo con la misma licencia y conservar estos avisos. Se ofrece **sin ninguna garantía**.

Origen del diseño: <https://github.com/sqtactical/PM-nRF54L15>

<sub>Las imágenes usan modelos simplificados de algunas piezas. El color negro es solo una propuesta. Proyecto independiente, sin relación con Meshtastic, Nordic, Ebyte ni Minew.</sub>
