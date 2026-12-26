[← Rev C.2](../README.md) · [Inicio](../../README.md) · [🇬🇧 English](README.en.md)

# PM-nRF54L15 · C.2 económica (rev C.2-ECO)

![Las dos caras de la placa](docs/caras.png)

La [rev C.2](../C.2/README.md) adaptada al **montaje económico de JLCPCB**: 2 capas, piezas por una cara y casi todas básicas. **El módulo nRF no viene montado: lo sueldas tú.**

- **Pinout y firmware**: los mismos de la [C.2](../C.2/README.md#pinout-usb-arriba-componentes-a-la-vista). RAW es la batería, unido a B+.
- **Estado**: diseñada y revisada con ERC/DRC. **No fabricada ni probada.**

## Qué cambia respecto a la C.2

| | C.2 | C.2-ECO |
|---|---|---|
| Montaje en JLCPCB | Estándar | Económico, de 2 a 50 placas |
| Capas | 4 (o 2, `-2L`) | 2 |
| Módulo nRF | Lo monta JLCPCB | **Lo sueldas tú** |
| USB-C | Empotrado | Apoyado encima: unos 3,3 mm de alto, sobresale 1,1 mm |
| Cargador | MCP73831, 100 o 470 mA | TP4054, 100 o 400 mA |
| LED de usuario / de carga | Verde / rojo, 0402 | Blanco / rojo, 0603 |
| Piezas no básicas | Casi todos los chips | 4: STM32, USB, protección USB y regulador |

**Costes fijos de montaje por pedido**: unos 22 $, frente a unos 64 $ de la C.2. Es un cálculo con las [tarifas de JLCPCB](https://jlcpcb.com/help/article/pcb-assembly-price) de diciembre de 2026, sin piezas, placa ni envío. El precio real lo da su web.

## Pedirla

1. Sube `fabricacion/gerbers.zip`: 2 capas, 1,6 mm.
2. Elige montaje **Economic**, cara superior, y sube `BOM.csv` y `CPL.csv`. El módulo U1 no está en la lista, a propósito.
3. **Revisa en la previsualización el giro de U2, U3, U4, U5, D1, D2, J1, LED1 y LED2.** No hemos podido comprobarlo con las huellas de JLCPCB.
4. Compra aparte el módulo E73-2G4M54LP(15) o E73-2G4M08S1FX.

## Soldar el módulo

Los 40 contactos quedan debajo, así que un soldador normal no llega. Hace falta aire caliente o placa calefactora.

1. Si los pads llegan sin estaño, pon una capa fina de pasta. Si ya lo traen, basta con flux.
2. Coloca el módulo con la antena hacia el borde contrario al USB, alineado con el recuadro blanco.
3. Calienta hasta que se asiente solo. No aprietes.
4. Antes de conectar nada, mide que no haya cortocircuito entre VCC y GND.

## Alimentación

- Batería LiPo de una celda en **B+** y **B-**. **Sin protección contra polaridad inversa**: usa baterías con protección.
- **Carga a 100 mA** de fábrica. Con el puente `400mA` (cara inferior) sube a unos 400 mA, solo para baterías de 400 mAh o más.
- RAW y B+ son el mismo punto: conecta la batería a uno de los dos, nunca 5 V.

## Regenerar

Igual que las demás, desde esta carpeta: `tools\build_sch.ps1`, `tools\build_pcb.ps1 -NoRoute` y `tools\export.ps1`.

## EasyEDA

En EasyEDA Pro, abre [`easyeda/PM-nRF54-C.2-ECO.epro2`](easyeda/PM-nRF54-C.2-ECO.epro2), el proyecto nativo ([qué tener en cuenta](../../rev-D/D/README.md#easyeda)).
