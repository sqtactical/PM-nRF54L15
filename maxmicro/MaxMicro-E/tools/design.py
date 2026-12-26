"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "2.1"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = os.environ.get("PM_5V") == "1"   # variante -5V: el pin RAW pasa a ser la salida de 5 V
REV = "MaxMicro E" + ("-5V" if V5 else "")
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hardware"))
KSYM = r"C:\Program Files\KiCad\10.0\share\kicad\symbols"
KFP = r"C:\Program Files\KiCad\10.0\share\kicad\footprints"
LIB = "promicro_nrf54"

# Modulo Minew ME54BS13 (nRF54LM20A, antes nRF54L20). Hoja de datos v1.0.0, p. 6-9
ME54 = {1: "GND", 2: "RF", 3: "GND", 4: "nRESET", 5: "SWDIO", 6: "SWCLK", 7: "D-", 8: "D+", 9: "VBUS", 10: "GND",
        11: "GND", 12: "P1.26", 13: "P1.23", 14: "P1.19", 15: "P1.18", 16: "P1.17", 17: "P1.16", 18: "P1.15", 19: "VCC", 20: "GND"}
GRID = {"A": "P0.04 P0.01 P0.00 P3.04 P1.01/NFC1 P1.02/NFC2 P1.06/AIN4 P1.00/AIN0 P1.04/AIN6 P1.30/AIN2",
        "B": "P0.02 P0.03 P3.03 P3.02 P3.01 P3.00 P1.07 P1.31/AIN1 P1.03/AIN7 P1.29/AIN3",
        "C": "P0.05 P0.06 P3.07 P3.08 P3.06 P3.05 P1.08 P1.05/AIN5 P2.04 P2.03",
        "D": "GND P0.07 P3.11 P3.10 P1.24 P3.09 P1.09 P2.10 P2.05 P2.02",
        "E": "GND P0.08 P3.12 P1.10 P1.22 P1.25 P1.28 P2.09 P2.07 P2.01",
        "F": "GND P0.09 P1.14 P1.13 P1.12 P1.11 P1.27 P2.06 P2.08 P2.00"}
for _c, _r in GRID.items():
    for _i, _n in enumerate(_r.split()): ME54[f"{_c}{_i}"] = _n

# Conector Pro Micro nRF52840 (nice!nano / SuperMini), funciones de Meshtastic nrf52_promicro_diy_tcxo.
# "006" = P0.06 del nRF52840. 1-12 izquierda (USB arriba, vista superior), 13-24 derecha, de arriba abajo
HDR = {1: ("006/SER2_RX", "SER2_RX"), 2: ("008/SER2_TX", "SER2_TX"), 3: ("GND", "GND"), 4: ("GND", "GND"),
       5: ("017/RXEN", "LORA_RXEN"), 6: ("020/GPS_TX", "GPS_TX"), 7: ("022/GPS_RX", "GPS_RX"), 8: ("024/GPS_EN", "GPS_EN"),
       9: ("100/BUTTON", "BUTTON"), 10: ("011/SCL", "I2C_SCL"), 11: ("104/SDA", "I2C_SDA"), 12: ("106/IO", "IO_106"),
       13: ("5V", "VSYS") if V5 else ("RAW", "VBAT"), 14: ("GND", "GND"), 15: ("RST", "NRF_RST"), 16: ("VCC", "+3V3"),
       17: ("031/BATT", "BATT_ADC"), 18: ("029/BUSY", "LORA_BUSY"), 19: ("002/MISO", "LORA_MISO"), 20: ("115/MOSI", "LORA_MOSI"),
       21: ("113/CS", "LORA_CS"), 22: ("111/SCK", "LORA_SCK"), 23: ("010/DIO1", "LORA_DIO1"), 24: ("009/LRST", "LORA_RST")}
R4 = "Resistor_SMD:R_0402_1005Metric"
C4 = "Capacitor_SMD:C_0402_1005Metric"
C6 = "Capacitor_SMD:C_0603_1608Metric"
L4 = "LED_SMD:LED_0402_1005Metric"
S5 = "Package_TO_SOT_SMD:SOT-23-5"
TP = "TestPoint:TestPoint_Pad_D1.0mm"

def two(ref, sym, val, fp, a, b, sch, pcb, mpn=""):
    return dict(ref=ref, sym=sym, val=val, fp=fp, nets={"1": a, "2": b}, sch=sch, pcb=pcb, mpn=mpn)

# pcb = (x, y, rotacion, cara) en mm desde la esquina superior izquierda; USB arriba
# MaxMicro: toda la potencia va en la cara inferior. El ETA6003 carga desde VBUS; el sistema sigue saliendo de VSYS (D1 desde USB, D2 desde bateria),
# asi que su salida SYS solo alimenta el camino de carga y RAW se comporta igual que en las demas versiones.
COMPS = [
 dict(ref="U1", sym=LIB + ":ME54BS13", val="ME54BS13", fp=LIB + ":ME54BS13",
      mpn="Minew ME54BS13-nRF54LM20A", sch=(115, 84), pcb=(9, 28.9, 180, "F"),
      # Mismo reparto por perifericos que las rev C.2 y D: radio en SPIM00 (P2.01/02/04), I2C en TWIM30 (P0, SCL en pin de reloj),
      # UART en P1, DIO1/BUSY/boton en P1 (P2 no tiene GPIOTE), bateria en entradas AIN
      nets={**{p: "GND" for p in ("1", "3", "10", "11", "20", "D0", "E0", "F0")}, "19": "+3V3", "9": "VBUS", "8": "USB_DP", "7": "USB_DM",
            "4": "NRF_RST", "5": "NRF_SWDIO", "6": "NRF_SWCLK",
            "E9": "LORA_SCK", "D9": "LORA_MOSI", "C8": "LORA_MISO", "A7": "LORA_CS", "A6": "LORA_DIO1", "A8": "LORA_BUSY", "A1": "LORA_RST",
            "F9": "LORA_RXEN", "D1": "I2C_SCL", "E1": "I2C_SDA", "14": "GPS_TX", "15": "GPS_RX", "12": "GPS_EN", "16": "SER2_TX", "17": "SER2_RX",
            "13": "BUTTON", "18": "IO_106", "A9": "BATT_ADC", "B9": "BAT_SENSE", "F8": "LED_USER"}),
 dict(ref="J2", sym=LIB + ":ProMicro_Header", val="ProMicro 2x12", fp=LIB + ":ProMicro_Header",
      mpn="2x tira 1x12 2.54mm", sch=(190, 65), pcb=(9, 0, 0, "F"), nets={str(k): v[1] for k, v in HDR.items()}),
 dict(ref="J1", sym="Connector:USB_C_Receptacle_USB2.0_16P", val="USB-C", fp=LIB + ":USB_C_MidMount_CB1.6",
      mpn="SHOU HAN TYPE-C 16P CB1.6 073 (LCSC C2906290) / GCT USB4510-03-1-A", sch=(35, 60), pcb=(9, 4.2, 180, "F"),
      nets={**{p: "GND" for p in ("A1", "A12", "B1", "B12", "SH")}, **{p: "VBUS" for p in ("A4", "A9", "B4", "B9")},
            "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DM", "B7": "USB_DM"}),
 dict(ref="U5", sym="Power_Protection:USBLC6-2P6", val="USBLC6-2P6", fp=LIB + ":SOT-666_LCSC", mpn="USBLC6-2P6",
      sch=(35, 110), pcb=(8.8, 10.2, 90, "F"),
      nets={"1": "USB_DP", "6": "USB_DP", "3": "USB_DM", "4": "USB_DM", "2": "GND", "5": "VBUS"}),
 dict(ref="U3", sym="Regulator_Linear:TLV75533PDRV", val="TLV75533PDRV", fp="Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm", mpn="TLV75533PDRVR",
      sch=(250, 60), pcb=(13.7, 18.45, 0, "B"), nets={"6": "VSYS", "4": "VSYS", "3": "GND", "7": "GND", "1": "+3V3"}),
 # K=1, A=2
 two("D1", "Device:D_Schottky", "RB168MM-40", "Diode_SMD:D_SOD-123", "VSYS", "VBUS", (300, 60), (13.4, 8.68, 180, "F"), "RB168MM-40TR (SOD-123FL, baja fuga)"),
 two("D2", "Device:D_Schottky", "RB160MM-30", "Diode_SMD:D_SOD-123", "VSYS", "VBAT", (300, 80), (13.4, 9.75, 180, "B"), "RB160MM-30TR (SOD-123FL)"),
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (75, 165), (10.48, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (90, 165), (7.075, 8.9, 90, "F")),
 two("R3", "Device:R", "100k", R4, "VBUS", "GND", (35, 200), (3.4, 9.75, 0, "F"), "descarga VBUS: la fuga de D1 no simula un USB conectado"),
 two("R6", "Device:R", "330", R4, "LED_USER", "LED_USER_A", (165, 145), (3.4, 18.8, 0, "F")),
 two("R8", "Device:R", "1M", R4, "VBAT", "BAT_SENSE", (240, 150), (10.9, 17.5, 0, "F")),
 two("R9", "Device:R", "1M", R4, "BAT_SENSE", "GND", (240, 190), (10.9, 16.4, 180, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Verde", L4, "GND", "LED_USER_A", (165, 185), (3.4, 19.9, 0, "F"), "LED 0402 verde"),
 two("C1", "Device:C", "22u", C6, "VBUS", "VBUS_RC", (260, 150), (3.65, 8.25, 0, "F"), "X5R 10V; con R25 amortigua el pico al enchufar el USB"),
 two("R25", "Device:R", "0.47", R4, "VBUS_RC", "GND", (245, 150), (5.6, 8.9, 270, "F"), "1%, en serie con C1"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.7, 16.3, 180, "B"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.85, 20.55, 0, "B"), "X5R 6.3V"),
 two("C5", "Device:C", "10u", C6, "+3V3", "GND", (320, 150), (9.2, 18.85, 0, "F"), "X5R 6.3V"),
 two("C6", "Device:C", "100n", C4, "+3V3", "GND", (260, 190), (8.7, 17.5, 0, "F")),
 two("C7", "Device:C", "1u", C4, "VBUS", "GND", (275, 190), (14.2, 19.4, 0, "F"), "X5R 10V"),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (12.7, 13.2, 90, "F")),
 two("C9", "Device:C", "100n", C4, "BAT_SENSE", "GND", (305, 190), (8.7, 16.4, 0, "F")),
 # ---- cargador conmutado, cara inferior ----
 dict(ref="U4", sym=LIB + ":ETA6003", val="ETA6003Q3Q", fp=LIB + ":QFN-16_3x3_ETA6003", mpn="ETA6003Q3Q", sch=(345, 60), pcb=(4.75, 13.2, 180, "B"),
      nets={"1": "CHG_SYS", "15": "CHG_SYS", "2": "VBUS", "3": "CHG_SW", "4": "CHG_SW", "5": "GND", "6": "GND", "7": "GND", "8": "GND", "9": "CHG_STAT",
            "10": "GND", "11": "ISET1", "12": "ISET2", "13": "CHG_2A", "14": "VBAT", "16": "VBAT", "17": "GND"}),
 two("L6", "Device:L", "1u", "Inductor_SMD:L_1008_2520Metric", "CHG_SYS", "CHG_SW", (380, 60), (11.35, 13.0, 270, "B"), "DFE252012F-1R0M=P2, Isat 4.7 A"),
 two("C4", "Device:C", "10u", "Capacitor_SMD:C_0805_2012Metric", "VBUS", "GND", (330, 110), (7.98, 13.7, 270, "B"), "X5R 25V, entrada del convertidor"),
 two("C20", "Device:C", "22u", C6, "CHG_SYS", "GND", (345, 110), (13.45, 12.9, 270, "B"), "X5R 6.3V"),
 two("C21", "Device:C", "22u", C6, "CHG_SYS", "GND", (360, 110), (15.02, 12.9, 270, "B"), "X5R 6.3V"),
 two("C22", "Device:C", "22u", C6, "VBAT", "GND", (375, 110), (7.3, 9.82, 0, "B"), "X5R 6.3V"),
 two("C23", "Device:C", "10u", C4, "CHG_SYS", "GND", (390, 110), (9.44, 11.0, 90, "B"), "X5R 6.3V, cerca de la salida del cargador"),
 two("C24", "Device:C", "10u", C4, "+3V3", "GND", (225, 190), (3.65, 30.45, 180, "B"), "X5R 6.3V, bajo la pata VDD del modulo"),
 two("R21", "Device:R", "510", R4, "ISET1", "GND", (330, 150), (3.5, 8.62, 0, "B"), "1%, 2 A = 1000/R"),
 two("R22", "Device:R", "2k", R4, "ISET2", "GND", (345, 150), (3.5, 9.56, 0, "B"), "1%, 0.5 A = 1000/R"),
 two("R23", "Device:R", "2k", R4, "ISET2", "CHG_1A", (360, 150), (3.5, 10.5, 0, "B"), "1%, suma 0.5 A con JP1"),
 two("R24", "Device:R", "10k", R4, "VBUS", "CHG_2A", (375, 150), (3.5, 7.68, 0, "B"), "fuerte: USB_DET es bajo por defecto y en bajo carga a 2 A"),
 two("JP1", "Jumper:SolderJumper_2_Open", "1A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_1A", "GND", (345, 185), (13.6, 22.9, 0, "B"), "(puente de soldadura)"),
 two("JP3", "Jumper:SolderJumper_2_Open", "2A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_2A", "GND", (345, 205), (13.6, 25.6, 0, "B"), "(puente de soldadura)"),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (390, 150), (3.4, 16.05, 180, "F")),
 # LED: K=1, A=2
 two("LED2", "Device:LED", "Rojo", L4, "CHG_STAT", "LED_CHG_A", (385, 195), (3.4, 14.95, 0, "F"), "LED 0402 rojo"),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 7.9, 20.3), ("TP2", "NRF_SWCLK", 10.1, 20.3)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"C23": "C15525", "R25": "C2089288", "C24": "C15525", "U4": "C5455585", "L6": "C435392", "C4": "C15850", "C20": "C59461", "C21": "C59461", "C22": "C59461", "R21": "C25123", "R22": "C4109", "R23": "C4109", "R24": "C25744", "R7": "C11702", "LED2": "C25503345",
        "U3": "C2861750", "U5": "C15999", "D1": "C509936", "D2": "C323857",
        "J1": "C2906290", "LED1": "C965793", "R1": "C25905", "R2": "C25905", "R3": "C25741", 
        "R6": "C25104", "R8": "C26083", "R9": "C26083", "C1": "C86295", "C2": "C19666", 
        "C3": "C1691", "C5": "C1691", "C6": "C1525", "C7": "C52923", "C8": "C1525", "C9": "C1525"}
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
# Par USB de alta velocidad (480 Mb/s) trazado a mano en F.Cu sobre el plano GND: 0.22 mm, separacion 0.15 mm (unos 90 ohm)
PW, PG = 0.22, 0.37
def _pair():
    o = []
    def path(net, pts): o.extend((net, *a, *b, PW) for a, b in zip(pts, pts[1:]))
    a, y, x, c = 5.9, 20.43, 13.55, PG / 2   # x central, y del tramo horizontal, x del canal junto a las patas del modulo
    k = 0.4142 * c                             # los codos de 45 grados mantienen la separacion
    path("USB_DP", [(9.34, 9.35), (9.34, 11.523), (a + c, 20.863 - a - c), (a + c, y - 1 - k), (a + 1 + k, y - c), (x - 0.6 + k, y - c), (x + c, y + 0.6 - k), (x + c, 23.95 - 0.3), (x + c + 0.3, 23.95), (15.0, 23.95)])
    path("USB_DM", [(8.26, 9.35), (8.26, 12.08), (a - c, 20.34 - a + c), (a - c, y - 1 + k), (a + 1 - k, y + c), (x - 0.6 - k, y + c), (x - c, y + 0.6 + k), (x - c, 25.05 - 0.4), (x - c + 0.4, 25.05), (15.0, 25.05)])
    path("USB_DP", [(9.25, 6.8), (9.25, 8.9), (9.34, 8.99), (9.34, 9.35)]); path("USB_DM", [(8.75, 6.8), (8.75, 8.5), (8.26, 8.99), (8.26, 9.35)])
    return [[n] + [round(v, 4) for v in r] for n, *r in o]
FIXV = [["GND", 8.8, 9.82], ["VBUS", 8.75, 10.55]]
KEEP = [0, 60, 1, 61]   # el modulo lleva su propia antena
def _fixed(): return _pair() + [["GND", 8.8, 9.28, 8.8, 9.82, 0.2], ["VBUS", 8.8, 11.12, 8.75, 10.55, 0.2]]
FIXED = _fixed()
FIXED += [["VBUS", 11.4, 6.8, 11.4, 8.4, 0.6], ["GND", 10.48, 9.41, 9.95, 9.3, 0.2]]
# cruce de los pares duplicados del USB-C (A6/B6 y A7/B7)
FIXED += [["VBUS", 6.6, 6.8, 6.6, 7.5, 0.4], ["VBUS", 6.6, 7.5, 6.3, 7.85, 0.4]]
FIXED += [["USB_DM", 9.75, 6.8, 9.75, 7.7, 0.15], ["USB_DP", 8.25, 6.8, 8.25, 7.45, 0.15], ["USB_DP", 8.25, 7.45, 8.1, 7.7, 0.15]]
# Planos de potencia (red, capa, poligono): 0 = F.Cu, 1 = B.Cu, 2 = In2. Vistos desde arriba.
_bat_in = [(15.27, 7.4), (15.27, 4.55), (13.95, 4.55), (13.95, 2.9), (15.27, 2.9), (15.27, 0.75), (16.6, 0.75), (16.6, 1.95), (15.67, 2.65)]   # paso hasta B+ junto al anclaje del USB
POURS = [
 ("VBUS", 0, [(11.3, 8.1), (12.2, 8.1), (12.2, 10.0), (10.05, 11.3), (10.05, 13.3), (8.82, 13.3), (8.82, 12.2), (9.72, 11.75), (9.72, 9.88), (11.3, 9.88)]),
 ("VBUS", 1, [(5.85, 12.82), (6.9, 12.82), (6.9, 12.12), (10.0, 12.12), (10.0, 13.23), (6.95, 13.23), (6.9, 13.1), (5.85, 13.1)]),
 ("VBUS", 2, [(2.3, 6.85), (3.0, 6.85), (3.0, 7.4), (11.75, 7.4), (11.75, 9.6), (2.3, 9.6)]),   # une los VBUS de los dos lados del USB-C
 ("CHG_SW", 1, [(5.85, 13.3), (6.85, 13.3), (6.95, 13.39), (11.5, 13.39), (11.5, 14.4), (10.85, 14.4), (10.45, 14.01), (6.85, 14.01), (6.75, 14.1), (5.85, 14.1)]),
 ("CHG_SYS", 1, [(5.82, 10.95), (11.0, 10.95), (15.5, 11.12), (15.5, 12.5), (13.1, 12.5), (10.15, 12.5), (10.15, 11.97), (6.75, 11.97), (6.75, 12.6), (5.82, 12.6)]),
 ("CHG_SYS", 2, [(4.7, 10.55), (7.35, 10.55), (7.35, 11.8), (4.7, 11.8)]),
 ("VBAT", 1, [(4.36, 12.12), (4.36, 9.9), (5.65, 8.6), (11.2, 8.6), (12.3, 7.5), (12.3, 7.4)] + _bat_in + [(15.67, 8.95), (12.3, 8.95), (12.3, 10.4), (11.2, 10.4), (11.2, 10.8), (5.67, 10.8), (5.67, 12.12), (5.34, 12.12), (5.34, 11.2), (4.66, 11.2), (4.66, 12.12)]),
 ("VBAT", 2, [(13.8, 7.0), (15.27, 7.0)] + _bat_in[1:] + [(15.67, 7.65), (13.8, 7.65)]),
 ("GND", 1, [(5.36, 14.3), (5.66, 14.3), (5.66, 14.55), (7.1, 14.55), (7.1, 14.2), (9.4, 14.2), (9.4, 15.75), (6.2, 15.75), (5.36, 15.2)]),
]
# vias de potencia
CHGV = [["VBUS", 6.3, 7.85], ["VBUS", 11.4, 7.75], ["GND", 9.95, 9.3]] + [["VBUS", x, y] for x, y in ((9.14, 12.46), (9.7, 12.4), (9.14, 13.02), (9.7, 12.96))] + [["CHG_SYS", 5.0, 10.8], ["CHG_SYS", 6.25, 11.45], ["CHG_SYS", 7.05, 11.45]] \
     + [["VBAT", 14.7, 7.32], ["VBAT", 14.1, 7.32], ["VBAT", 14.3, 3.35], ["VBAT", 14.3, 4.1], ["VBAT", 14.95, 3.7]] \
     + [["GND", x, y] for x, y in ((6.65, 15.4), (7.25, 15.45), (8.0, 15.45), (8.95, 15.45), (4.25, 12.7), (5.25, 12.7), (4.25, 13.7), (5.25, 13.7))]
# pistas cortas en B.Cu: patas GND del cargador contra su pad central (PGND, pata 5, va aparte) y C22 a la via de U5
FIXB = [["GND", x, 14.725, x, 13.6, 0.25] for x in (5.0, 4.5, 4.0)] + [["GND", 3.225, 13.45, 4.2, 13.45, 0.25], ["GND", 8.175, 9.82, 8.8, 9.82, 0.4], ["CHG_SYS", 5.0, 11.675, 5.0, 10.8, 0.3], ["+3V3", 12.81, 19.1, 12.81, 20.5, 0.3]]
# resistencias de corriente junto al cargador
def _pb(net, w, *pts): FIXB.extend([net, *a, *b, w] for a, b in zip(pts, pts[1:]))
_pb("ISET2", 0.15, (3.1, 12.45), (2.99, 12.2), (2.99, 9.56)); _pb("ISET1", 0.15, (3.0, 12.95), (2.45, 12.95), (2.45, 8.87), (2.7, 8.62), (2.99, 8.62))
_pb("GND", 0.25, (4.01, 9.56), (4.01, 8.62), (4.27, 8.62), (4.6, 9.15)); _pb("CHG_1A", 0.15, (4.01, 10.5), (3.6, 10.5), (3.5, 10.4), (3.5, 6.88))
_pb("CHG_2A", 0.15, (4.0, 11.5), (3.55, 11.45)); _pb("CHG_2A", 0.15, (4.01, 7.68), (4.32, 7.68), (4.65, 7.35)); _pb("VBUS", 0.25, (2.99, 7.68), (2.55, 7.2))
FIXED += [["VBUS", 2.55, 7.2, 3.0, 7.95, 0.3]]
CHGV += [["CHG_2A", 3.55, 11.45], ["CHG_2A", 4.65, 7.35], ["CHG_1A", 3.5, 6.88], ["GND", 4.6, 9.15], ["VBUS", 2.55, 7.2]]
FIXB += [["USB_DM", 8.75, 7.7, 9.75, 7.7, 0.15], ["USB_DP", 8.1, 7.7, 8.1, 8.25, 0.15], ["USB_DP", 8.1, 8.25, 9.27, 8.25, 0.15]]
CHGV += [["USB_DM", 8.75, 7.7], ["USB_DM", 9.75, 7.7], ["USB_DP", 8.1, 7.7], ["USB_DP", 9.27, 8.25]]
# red amortiguadora del USB (C1 + R25) y condensador junto al cargador (C23)
FIXED += [["VBUS_RC", 4.425, 8.25, 5.6, 8.39, 0.4], ["GND", 5.6, 9.41, 4.6, 9.15, 0.4]]
FIXB += [["GND", 9.44, 10.52, 9.44, 10.1, 0.3], ["GND", 9.44, 10.1, 9.16, 9.82, 0.3], ["GND", 9.16, 9.82, 8.8, 9.82, 0.3]]
# J1.A12: via fija de masa
FIXED += [["GND", 5.8, 6.8, 5.2, 7.0, 0.25]]
CHGV += [["GND", 5.2, 7.0]]
NOPOUR = [(3.6, 14.07), (5.75, 14.07), (5.75, 14.24), (5.34, 14.24), (5.34, 15.4), (5.16, 15.4), (5.16, 14.24), (3.6, 14.24)]
