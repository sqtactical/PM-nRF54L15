"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "2.0"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = os.environ.get("PM_5V") == "1"   # variante -5V: el pin RAW pasa a ser la salida de 5 V
L2 = __import__("os").environ.get("PM_2L") == "1"   # version de 2 capas
REV = "E" + ("-5V" if V5 else "") + ("-2L" if L2 else "")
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
      sch=(250, 60), pcb=(13.4, 11.2, 0, "F"), nets={"6": "VSYS", "4": "VSYS", "3": "GND", "7": "GND", "1": "+3V3"}),
 dict(ref="U4", sym=LIB + ":MCP73831_DFN8", val="MCP73831-2-MC", fp=LIB + ":DFN-8_3x2_LCSC", mpn="MCP73831T-2ACI/MC",
      sch=(250, 110), pcb=(4.4, 10.4, 270, "F"), nets={"1": "VBUS", "2": "VBUS", "3": "VBAT", "4": "VBAT", "5": "CHG_STAT", "6": "GND", "8": "PROG", "9": "GND"}),
 # K=1, A=2
 two("D1", "Device:D_Schottky", "RB168MM-40", "Diode_SMD:D_SOD-123", "VSYS", "VBUS", (300, 60), (13.4, 8.68, 180, "F"), "RB168MM-40TR (SOD-123FL, baja fuga)"),
 two("D2", "Device:D_Schottky", "RB160MM-30", "Diode_SMD:D_SOD-123", "VSYS", "VBAT", (300, 80), (13.3, 17.55, 180, "F"), "RB160MM-30TR (SOD-123FL)"),
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (75, 165), (10.48, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (90, 165), (7.075, 8.9, 270, "F")),
 two("R3", "Device:R", "100k", R4, "VBUS", "GND", (35, 200), (10.5, 11.7, 90, "F"), "descarga VBUS: la fuga de D1 no simula un USB conectado"),
 two("R5", "Device:R", "10k", R4, "PROG", "GND", (290, 110), (5.95, 13.0, 90, "F")),
 two("R10", "Device:R", "2.7k", R4, "PROG", "PROG_470", (320, 110), (3.4, 13.85, 0, "F")),
 two("JP1", "Jumper:SolderJumper_2_Open", "470mA", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "PROG_470", "GND", (350, 110), (4.8, 17.95, 0, "B"), "(puente de soldadura)"),
 two("R6", "Device:R", "1k", R4, "LED_USER", "LED_USER_A", (165, 145), (3.4, 18.8, 0, "F")),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (215, 145), (3.4, 16.05, 180, "F")),
 two("R8", "Device:R", "1M", R4, "VBAT", "BAT_SENSE", (240, 150), (6.4, 17.5, 0, "F")),
 two("R9", "Device:R", "1M", R4, "BAT_SENSE", "GND", (240, 190), (6.4, 16.4, 180, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Verde", L4, "GND", "LED_USER_A", (165, 185), (3.4, 19.9, 0, "F"), "LED 0402 verde"),
 two("LED2", "Device:LED", "Rojo", L4, "CHG_STAT", "LED_CHG_A", (215, 185), (3.4, 14.95, 0, "F"), "LED 0402 rojo"),
 two("C1", "Device:C", "4.7u", C6, "VBUS", "GND", (260, 150), (4.0, 8.25, 0, "F"), "X5R 10V"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.9, 13.3, 180, "F"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.9, 14.9, 0, "F"), "X5R 10V"),
 two("C4", "Device:C", "4.7u", C6, "VBAT", "GND", (305, 150), (3.9, 12.5, 0, "F"), "X5R 10V"),
 two("C5", "Device:C", "10u", C6, "+3V3", "GND", (320, 150), (6.4, 19.85, 0, "F"), "X5R 10V"),
 two("C6", "Device:C", "100n", C4, "+3V3", "GND", (260, 190), (6.4, 18.55, 0, "F")),
 two("C7", "Device:C", "1u", C4, "VBUS", "GND", (275, 190), (14.2, 19.4, 0, "F"), "X5R 10V"),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (10.5, 14.2, 90, "F")),
 two("C9", "Device:C", "100n", C4, "BAT_SENSE", "GND", (305, 190), (6.4, 15.3, 0, "F")),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 7.9, 20.3), ("TP2", "NRF_SWCLK", 10.1, 20.3)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"U3": "C2861750", "U4": "C411870", "U5": "C15999", "D1": "C509936", "D2": "C323857",
        "J1": "C2906290", "LED1": "C965793", "LED2": "C25503345", "R1": "C25905", "R2": "C25905", "R10": "C25885", "R3": "C25741", 
        "R5": "C25744", "R6": "C11702", "R7": "C11702", "R8": "C26083", "R9": "C26083", "C1": "C19666", "C2": "C19666", "C4": "C19666",
        "C3": "C19702", "C5": "C19702", "C6": "C1525", "C7": "C52923", "C8": "C1525", "C9": "C1525"}
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
# Par USB de alta velocidad (480 Mb/s) trazado a mano en F.Cu sobre el plano GND: 0.22 mm, separacion 0.15 mm (unos 90 ohm)
PW, PG = 0.22, 0.37
def _pair():
    o = []
    def path(net, pts): o.extend((net, *a, *b, PW) for a, b in zip(pts, pts[1:]))
    a, y, x, c = 8.8, 20.43, 13.55, PG / 2   # x central, y del tramo horizontal, x del canal junto a las patas del modulo
    k = 0.4142 * c                             # los codos de 45 grados mantienen la separacion
    path("USB_DP", [(9.34, 9.35), (9.34, 11.05), (9.34, 12.3), (a + c, 12.3 + 0.54 - c), (a + c, y - 1 - k), (a + 1 + k, y - c), (x - 0.6 + k, y - c), (x + c, y + 0.6 - k), (x + c, 23.95 - 0.3), (x + c + 0.3, 23.95), (15.0, 23.95)])
    path("USB_DM", [(8.26, 9.35), (8.26, 11.05), (8.26, 12.3), (a - c, 12.3 + 0.54 - c), (a - c, y - 1 + k), (a + 1 - k, y + c), (x - 0.6 - k, y + c), (x - c, y + 0.6 + k), (x - c, 25.05 - 0.4), (x - c + 0.4, 25.05), (15.0, 25.05)])
    path("USB_DP", [(9.25, 6.8), (9.25, 8.9), (9.34, 8.99), (9.34, 9.35)]); path("USB_DM", [(8.75, 6.8), (8.75, 8.5), (8.26, 8.99), (8.26, 9.35)])
    return [[n] + [round(v, 4) for v in r] for n, *r in o]
FIXED = _pair()
