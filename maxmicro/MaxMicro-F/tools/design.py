"""Datos del diseno: unica fuente para esquema y PCB."""
import os
NAME = "promicro_nrf54"
VER = "2.1"   # ver VERSIONES.md: el primer numero cambia si cambia lo que hace algun pin
V5 = os.environ.get("PM_5V") == "1"   # variante -5V: el pin RAW pasa a ser la salida de 5 V
REV = "MaxMicro F" + ("-5V" if V5 else "")
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hardware"))
KSYM = r"C:\Program Files\KiCad\10.0\share\kicad\symbols"
KFP = r"C:\Program Files\KiCad\10.0\share\kicad\footprints"
LIB = "promicro_nrf54"

# nRF54LM20A-QGAA (antes nRF54L20), QFN52 6x6 mm. Hoja de datos v1.0, tabla 82
QFN = dict(enumerate("P2.01/SCK P2.02/SDO P2.03 P2.04/SDI P2.05/CSN VDD P1.29/AIN3 P1.30/AIN2 P1.31/AIN1 P1.00/AIN0 P1.01/NFC1 P1.02/NFC2 P1.03/AIN7 "
    "P1.04/AIN6 P1.05/AIN5 P1.06/AIN4 VBUS DECUSB D+ D- TXRTUNE P1.07 P1.08 P1.09 P0.03 P0.04 "
    "P0.06 P0.07 P0.08 P0.09 SWDCLK SWDIO nRESET ANT VSS DECRF XC1 XC2 P1.15 "
    "P1.16 P1.18 VDD DCC DECD VSS DECA P1.19 XL1 XL2 P1.24 VDD P2.00 VSS".split(), 1))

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
C2 = "Capacitor_SMD:C_0201_0603Metric"
R2 = "Resistor_SMD:R_0201_0603Metric"
I2 = "Inductor_SMD:L_0201_0603Metric"
S5 = "Package_TO_SOT_SMD:SOT-23-5"
TP = "TestPoint:TestPoint_Pad_D1.0mm"

def two(ref, sym, val, fp, a, b, sch, pcb, mpn=""):
    return dict(ref=ref, sym=sym, val=val, fp=fp, nets={"1": a, "2": b}, sch=sch, pcb=pcb, mpn=mpn)

# pcb = (x, y, rotacion, cara) en mm desde la esquina superior izquierda; USB arriba
# MaxMicro: toda la potencia va en la cara inferior. El ETA6003 carga desde VBUS; el sistema sigue saliendo de VSYS (D1 desde USB, D2 desde bateria),
# asi que su salida SYS solo alimenta el camino de carga y RAW se comporta igual que en las demas versiones.
COMPS = [
 dict(ref="U1", sym=LIB + ":nRF54LM20A_QFN52", val="nRF54LM20A-QGAA", fp=LIB + ":QFN-52_6x6_P0.4",
      mpn="nRF54LM20A-QGAA-R7", sch=(115, 74), pcb=(8.0, 21.5, 270, "F"),
      # Mismo reparto por perifericos que las otras revisiones: radio en SPIM00 (P2.01/02/04), I2C en TWIM30 (P0, SCL en pin de reloj),
      # UART en P1, DIO1/BUSY en P1 y boton en P0 (P2 no tiene GPIOTE), bateria en entradas AIN
      nets={"1": "LORA_SCK", "2": "LORA_MOSI", "3": "LORA_RST", "4": "LORA_MISO", "7": "LORA_DIO1", "8": "LORA_CS", "9": "LORA_BUSY", "10": "BAT_SENSE", "12": "LORA_RXEN", "13": "BATT_ADC",
            "14": "SER2_TX", "15": "SER2_RX", "17": "VBUS", "18": "DECUSB", "19": "USB_DP", "20": "USB_DM", "21": "TXRTUNE",
            "22": "GPS_TX", "23": "GPS_RX", "24": "GPS_EN", "25": "LED_USER", "26": "IO_106", "27": "BUTTON", "28": "I2C_SCL", "29": "I2C_SDA",
            "31": "NRF_SWCLK", "32": "NRF_SWDIO", "33": "NRF_RST", "34": "RF_ANT", "36": "DECRF", "37": "XC1", "38": "XC2",
            "43": "DCC", "44": "DECD", "46": "DECA", "48": "XL1", "49": "XL2", **{p: "+3V3" for p in ("6", "42", "51")}, **{p: "GND" for p in ("35", "45", "53")}}),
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
 two("R1", "Device:R", "5.1k", R4, "CC1", "GND", (20, 155), (10.48, 8.9, 270, "F")),
 two("R2", "Device:R", "5.1k", R4, "CC2", "GND", (45, 155), (7.075, 8.9, 90, "F")),
 two("R3", "Device:R", "100k", R4, "VBUS", "GND", (35, 200), (3.4, 9.75, 0, "F"), "descarga VBUS: la fuga de D1 no simula un USB conectado"),
 two("R6", "Device:R", "330", R4, "LED_USER", "LED_USER_A", (165, 145), (3.4, 25.3, 0, "F")),
 two("R8", "Device:R", "1M", R4, "VBAT", "BAT_SENSE", (240, 150), (15.17, 19.9, 270, "F")),
 two("R9", "Device:R", "1M", R4, "BAT_SENSE", "GND", (240, 190), (14.4, 17.25, 0, "F")),
 # LED: K=1, A=2
 two("LED1", "Device:LED", "Verde", L4, "GND", "LED_USER_A", (165, 185), (3.4, 26.35, 0, "F"), "LED 0402 verde"),
 two("C1", "Device:C", "22u", C6, "VBUS", "VBUS_RC", (260, 150), (3.65, 8.25, 0, "F"), "X5R 10V; con R25 amortigua el pico al enchufar el USB"),
 two("R25", "Device:R", "0.47", R4, "VBUS_RC", "GND", (245, 150), (5.6, 8.9, 270, "F"), "1%, en serie con C1"),
 two("C2", "Device:C", "4.7u", C6, "VSYS", "GND", (275, 150), (13.7, 16.3, 180, "B"), "X5R 10V"),
 two("C3", "Device:C", "10u", C6, "+3V3", "GND", (290, 150), (13.85, 20.55, 0, "B"), "X5R 6.3V"),
 two("C8", "Device:C", "100n", C4, "NRF_RST", "GND", (290, 190), (3.4, 27.4, 0, "F")),
 two("C9", "Device:C", "100n", C4, "BAT_SENSE", "GND", (305, 190), (14.4, 16.2, 0, "F")),
 two("C5", "Device:C", "10u", C4, "+3V3", "GND", (60, 150), (14.9, 26.6, 90, "F"), "X5R 6.3V, reserva de VDD"),
 two("C6", "Device:C", "100n", C2, "+3V3", "GND", (77, 150), (12.05, 23.6, 270, "F"), "X5R, VDD pin 42"),
 two("C10", "Device:C", "100n", C2, "+3V3", "GND", (94, 150), (12.4, 18.2, 0, "F"), "X5R, VDD pin 51"),
 two("C11", "Device:C", "100n", C2, "+3V3", "GND", (111, 150), (8.6, 17.54, 0, "F"), "X5R, VDD pin 6"),
 two("C7", "Device:C", "4.7u", C4, "VBUS", "GND", (128, 150), (3.435, 18.89, 90, "F"), "X5R 10V, VBUS pin 17"),
 two("C12", "Device:C", "2.2u", C2, "DECUSB", "GND", (145, 150), (3.7, 20.62, 180, "F"), "X5R 6.3V"),
 two("C13", "Device:C", "4.7u", C2, "DECD_R", "GND", (60, 180), (15.1, 23.45, 270, "F"), "X5R 6.3V"),
 two("C14", "Device:C", "2.2u", C2, "DECA", "GND", (77, 180), (11.96, 21.7, 270, "F"), "X5R 6.3V"),
 two("C15", "Device:C", "1.0p", C2, "DECRF", "GND", (94, 180), (9.3, 26.15, 270, "F"), "C0G"),
 two("C16", "Device:C", "1.2p", C2, "RF_1", "GND", (111, 180), (9.65, 27.3, 0, "F"), "C0G"),
 two("C17", "Device:C", "1.5p", C2, "RF_2", "GND", (128, 180), (6.1, 27.3, 180, "F"), "C0G"),
 two("C19", "Device:C", "NC", C2, "RF_4", "GND", (145, 180), (9.98, 29.12, 0, "F"), "sin montar: ajuste de antena"),
 two("L1", "Device:L", "4.7u", "Inductor_SMD:L_0603_1608Metric", "DCC", "DECD", (60, 210), (13.4, 23.4, 90, "F"), "LQM18PN4R7MFRL, convertidor DC/DC"),
 two("L2", "Device:L", "3.6n", I2, "RF_ANT", "RF_1", (77, 210), (8.5, 25.75, 270, "F"), "LQP03TN3N6B02D"),
 two("L3", "Device:L", "4.7n", I2, "RF_1", "RF_2", (94, 210), (7.6, 26.9, 180, "F"), "LQP03TN4N7H02D"),
 two("L4", "Device:L", "3.3n", I2, "RF_2", "RF_3", (111, 210), (7.6, 27.7, 0, "F"), "LQP03TN3N3B02D"),
 two("L5", "Device:L", "1.0n", I2, "DECRF", "DECA", (128, 210), (10.1, 26.15, 270, "F"), "LQP03TN1N0B02D"),
 two("FB1", "Device:FerriteBead", "120R", I2, "DECA", "DECD", (145, 210), (13.2, 21.45, 0, "F"), "BLM03AG121SN1D"),
 two("R11", "Device:R", "2.2", R2, "DECD", "DECD_R", (60, 240), (14.95, 22.3, 0, "F"), "1%"),
 two("R12", "Device:R", "200", R2, "TXRTUNE", "GND", (77, 240), (3.7, 21.94, 180, "F"), "1%"),
 two("R13", "Device:R", "0", R4, "RF_3", "RF_4", (94, 240), (8.79, 28.61, 270, "F"), "0 ohm aqui: antena ceramica"),
 two("R14", "Device:R", "NC", R4, "RF_3", "RF_5", (111, 240), (10.22, 28.13, 0, "F"), "0 ohm aqui en vez de en R13: salida IPEX"),
 two("Y2", "Device:Crystal", "32.768kHz", "Crystal:Crystal_SMD_2012-2Pin_2.0x1.2mm", "XL1", "XL2", (128, 240), (13.1, 19.8, 180, "F"), "SC-20S, 9 pF, 20 ppm"),
 dict(ref="Y1", sym="Device:Crystal_GND24", val="32MHz", fp="Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm", mpn="CX2016DB32000D0FLJCC, 8 pF, 10 ppm", sch=(190, 200), pcb=(12.7, 26.55, 0, "F"),
      nets={"1": "XC1", "3": "XC2", "2": "GND", "4": "GND"}),
 dict(ref="AE1", sym="Device:Antenna_Chip", val="2450AT18A100E", fp="RF_Antenna:Johanson_2450AT18x100", mpn="Johanson 2450AT18A100E", sch=(145, 240), pcb=(5.95, 30.75, 270, "F"),
      nets={"1": "RF_4"}),
 dict(ref="J5", sym="Connector:Conn_Coaxial", val="IPEX", fp="Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical", mpn="Hirose U.FL-R-SMT-1(10)", sch=(215, 235), pcb=(13.2, 31.1, 270, "F"),
      nets={"1": "RF_5", "2": "GND"}),
 # ---- cargador conmutado, cara inferior ----
 dict(ref="U4", sym=LIB + ":ETA6003", val="ETA6003Q3Q", fp=LIB + ":QFN-16_3x3_ETA6003", mpn="ETA6003Q3Q", sch=(345, 60), pcb=(4.75, 13.2, 180, "B"),
      nets={"1": "CHG_SYS", "15": "CHG_SYS", "2": "VBUS", "3": "CHG_SW", "4": "CHG_SW", "5": "GND", "6": "GND", "7": "GND", "8": "GND", "9": "CHG_STAT",
            "10": "GND", "11": "ISET1", "12": "ISET2", "13": "CHG_2A", "14": "VBAT", "16": "VBAT", "17": "GND"}),
 two("L6", "Device:L", "1u", "Inductor_SMD:L_1008_2520Metric", "CHG_SYS", "CHG_SW", (380, 60), (11.344, 13.0, 270, "B"), "DFE252012F-1R0M=P2, Isat 4.7 A"),
 two("C4", "Device:C", "10u", "Capacitor_SMD:C_0805_2012Metric", "VBUS", "GND", (330, 110), (7.98, 13.7, 270, "B"), "X5R 25V, entrada del convertidor"),
 two("C20", "Device:C", "22u", C6, "CHG_SYS", "GND", (345, 110), (13.45, 12.9, 270, "B"), "X5R 6.3V"),
 two("C21", "Device:C", "22u", C6, "CHG_SYS", "GND", (360, 110), (15.02, 12.9, 270, "B"), "X5R 6.3V"),
 two("C22", "Device:C", "22u", C6, "VBAT", "GND", (375, 110), (7.3, 9.82, 0, "B"), "X5R 6.3V"),
 two("C23", "Device:C", "10u", C4, "CHG_SYS", "GND", (390, 110), (9.44, 11.0, 90, "B"), "X5R 6.3V, cerca de la salida del cargador"),
 two("R21", "Device:R", "510", R4, "ISET1", "GND", (330, 150), (3.5, 8.62, 0, "B"), "1%, 2 A = 1000/R"),
 two("R22", "Device:R", "2k", R4, "ISET2", "GND", (345, 150), (3.5, 9.56, 0, "B"), "1%, 0.5 A = 1000/R"),
 two("R23", "Device:R", "2k", R4, "ISET2", "CHG_1A", (360, 150), (3.5, 10.5, 0, "B"), "1%, suma 0.5 A con JP1"),
 two("R24", "Device:R", "10k", R4, "VBUS", "CHG_2A", (375, 150), (3.5, 7.68, 0, "B"), "fuerte: USB_DET es bajo por defecto y en bajo carga a 2 A"),
 two("JP1", "Jumper:SolderJumper_2_Open", "1A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_1A", "GND", (345, 185), (13.6, 22.9, 0, "B"), "(puente de soldadura)"),
 two("JP3", "Jumper:SolderJumper_2_Open", "2A", "Jumper:SolderJumper-2_P1.3mm_Open_Pad1.0x1.5mm", "CHG_2A", "GND", (345, 205), (13.6, 25.6, 0, "B"), "(puente de soldadura)"),
 two("R7", "Device:R", "1k", R4, "VBUS", "LED_CHG_A", (390, 150), (9.6, 14.4, 180, "F")),
 # LED: K=1, A=2
 two("LED2", "Device:LED", "Rojo", L4, "CHG_STAT", "LED_CHG_A", (385, 195), (11.7, 14.4, 180, "F"), "LED 0402 rojo"),
]
for i, (ref, net, x, y) in enumerate([("TP1", "NRF_SWDIO", 7.25, 22.25), ("TP2", "NRF_SWCLK", 8.75, 20.75)]):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val=net, fp=TP, mpn="(pad)", sch=(170 + 15 * i, 235),
                      pcb=(x, y, 0, "B"), nets={"1": net}))
for ref, net, x, sx in (("J3", "VBAT", 16.62, 255), ("J4", "GND", 1.38, 270)):
    COMPS.append(dict(ref=ref, sym="Connector:TestPoint", val="BAT+" if net == "VBAT" else "BAT-",
                      fp=LIB + ":BatHole", mpn="(agujero)", sch=(sx, 235), pcb=(x, 1.25, 0, "F"), nets={"1": net}))
# Referencias LCSC para el montaje
LCSC = {"C23": "C15525", "R25": "C2089288", "U4": "C5455585", "L6": "C435392", "C4": "C15850", "C20": "C59461", "C21": "C59461", "C22": "C59461", "R21": "C25123", "R22": "C4109", "R23": "C4109", "R24": "C25744", "R7": "C11702", "LED2": "C25503345",
        "U3": "C2861750", "U5": "C15999", "D1": "C509936", "D2": "C323857",
        "J1": "C2906290", "LED1": "C965793", "R1": "C25905", "R2": "C25905", "R3": "C25741", 
        "R6": "C25104", "R8": "C26083", "R9": "C26083", "C1": "C86295", "C2": "C19666", 
        "C3": "C1691", "C5": "C15525", "C6": "C76934", "C10": "C76934", "C11": "C76934", "C7": "C335105",
        "C12": "C76933", "C13": "C2880368", "C14": "C76933", "C15": "C85893", "C16": "C85895", "C17": "C161414", "L1": "C114862", "L2": "C162616", "L3": "C86126",
        "L4": "C98045", "L5": "C98039", "FB1": "C97850", "R11": "C138154", "R12": "C274337", "R13": "C17168", "Y1": "C1985268", "Y2": "C97603", "AE1": "C89334", "J5": "C88373",
        "C8": "C1525", "C9": "C1525"}
EASY = os.environ.get("EASY") == "1"   # variante para importar en EasyEDA: sin PWR_FLAG ni redes "unconnected-"
# Pistas fijas en F.Cu sobre el plano GND: par USB de alta velocidad (0.22 mm, separacion 0.15 mm, unos 90 ohm) y salida de antena (0.35 mm)
FIXV = [["GND", 8.8, 9.82], ["VBUS", 8.75, 10.55], ["GND", 3.36, 20.2], ["VBUS", 3.98, 20.03], ["+3V3", 11.7, 24.6], ["+3V3", 11.6, 17.85], ["+3V3", 8.33, 16.92], ["DECA", 12.42, 21.32], ["DECA", 10.6, 26.55]]   # vias fijas
def _fixed():
    o = []
    def path(net, w, pts): o.extend([net, *a, *b, w] for a, b in zip(pts, pts[1:]))
    # diagonal de 45 grados desde la proteccion ESD hasta la izquierda del chip, con la separacion constante
    path("USB_DP", 0.22, [(9.25, 6.8), (9.25, 8.9), (9.34, 8.99), (9.34, 11.523), (2.87, 17.993), (2.87, 20.9), (3.07, 21.1), (5.0, 21.1)])
    path("USB_DM", 0.22, [(8.75, 6.8), (8.75, 8.5), (8.26, 8.99), (8.26, 12.08), (2.5, 17.84), (2.5, 21.1), (2.9, 21.5), (5.0, 21.5)])
    path("RF_ANT", 0.2, [(8.4, 24.5), (8.4, 25.0), (8.5, 25.1), (8.5, 25.43)])
    path("RF_1", 0.35, [(8.5, 26.07), (8.5, 26.9), (7.92, 26.9)]); path("RF_1", 0.35, [(8.5, 26.9), (8.9, 27.3), (9.33, 27.3)])
    path("RF_2", 0.35, [(7.28, 26.9), (7.28, 27.7)]); path("RF_2", 0.35, [(7.28, 27.3), (6.42, 27.3)])
    path("RF_3", 0.35, [(7.92, 27.7), (8.39, 27.7), (8.79, 28.1), (9.71, 28.13)]); path("RF_4", 0.35, [(8.79, 29.12), (8.61, 29.3), (5.95, 29.3)]); path("RF_4", 0.35, [(8.79, 29.12), (9.66, 29.12)])
    path("RF_5", 0.35, [(10.73, 28.13), (10.9, 28.13), (12.39, 29.62), (13.2, 29.62)])
    path("DECRF", 0.2, [(9.2, 24.5), (9.2, 25.4), (9.3, 25.5), (9.3, 25.83), (10.1, 25.83)])
    path("DECA", 0.2, [(10.1, 26.47), (10.6, 26.55)]); path("DECA", 0.2, [(11.0, 21.5), (11.7, 21.5), (11.96, 21.38), (12.88, 21.38)])
    path("XC1", 0.15, [(9.6, 24.5), (9.6, 25.1), (9.84, 25.34), (10.9, 25.34), (11.1, 25.54), (11.1, 26.9), (11.3, 27.1), (11.8, 27.1)])
    path("XC2", 0.15, [(10.0, 24.5), (10.0, 24.96), (10.1, 25.06), (12.9, 25.06), (13.4, 25.56), (13.4, 26.0)])
    path("XL2", 0.15, [(11.0, 20.3), (12.4, 20.3), (12.4, 19.9)]); path("XL1", 0.15, [(11.0, 20.7), (13.4, 20.7), (13.8, 20.3), (13.8, 19.8)])
    path("DECD", 0.15, [(11.0, 22.3), (11.4, 22.3), (11.59, 22.49), (12.9, 22.49), (13.4, 22.61)]); path("DECD", 0.2, [(13.52, 21.45), (13.52, 22.5), (14.0, 22.3), (14.63, 22.3)])
    path("DECD_R", 0.2, [(15.27, 22.3), (15.27, 22.96), (15.1, 23.13)])
    path("DCC", 0.15, [(11.0, 22.7), (11.4, 22.7), (11.52, 22.82), (12.3, 22.82), (12.6, 23.12), (12.6, 23.9), (12.89, 24.19), (13.4, 24.19)])
    path("+3V3", 0.2, [(11.0, 23.1), (11.38, 23.1), (11.6, 23.32), (11.6, 24.5), (11.7, 24.6)]); path("+3V3", 0.2, [(11.6, 23.28), (12.05, 23.28)])
    path("+3V3", 0.2, [(11.0, 19.5), (11.6, 19.5), (11.75, 19.35), (11.75, 18.5), (12.05, 18.2)]); path("+3V3", 0.2, [(12.08, 18.2), (11.95, 18.2), (11.6, 17.85)])
    path("+3V3", 0.2, [(8.4, 18.5), (8.4, 17.6), (8.33, 17.54), (8.33, 16.92)])
    path("GND", 0.2, [(9.8, 21.9), (11.7, 21.9), (11.96, 22.02)]); path("GND", 0.2, [(8.8, 23.2), (8.8, 24.5)])
    path("GND", 0.2, [(8.8, 9.28), (8.8, 9.82)]); path("VBUS", 0.2, [(8.8, 11.12), (8.8, 10.55)])
    path("GND", 0.2, [(3.38, 20.62), (3.36, 20.2)]); path("DECUSB", 0.2, [(5.0, 20.7), (4.1, 20.7), (4.02, 20.62)]); path("TXRTUNE", 0.15, [(5.0, 21.9), (4.1, 21.9), (4.02, 21.94)])
    path("VBUS", 0.2, [(5.0, 20.3), (4.6, 20.3), (4.33, 20.03), (3.98, 20.03), (3.5, 19.5)])
    # salidas de las patas de 0.4 mm: cada una con su via alternada
    for net, pts in (("LORA_MISO", [(9.2, 18.5), (9.2, 18.15), (9.55, 17.8), (9.55, 17.5)]), ("LORA_RST", [(9.6, 18.5), (9.6, 18.17), (10.04, 17.73), (10.04, 16.85)]),
                     ("LORA_MOSI", [(10.0, 18.5), (10.0, 18.19), (10.5, 17.69), (10.5, 17.45)]), ("LORA_SCK", [(10.4, 18.5), (10.4, 18.21), (11.03, 17.58), (11.03, 16.85)]),
                     ("LORA_DIO1", [(8.0, 18.5), (8.0, 18.1), (7.84, 17.94), (7.84, 17.0), (7.68, 16.84)]), ("LORA_CS", [(7.6, 18.5), (7.6, 18.1), (7.36, 17.86), (7.36, 17.45)]),
                     ("LORA_BUSY", [(7.2, 18.5), (7.2, 18.1), (6.89, 17.79), (6.89, 16.84)]), ("BAT_SENSE", [(6.8, 18.5), (6.8, 18.1), (6.42, 17.72), (6.42, 17.45)]),
                     ("SER2_TX", [(5.0, 19.1), (4.6, 19.1), (4.2, 18.7)]), ("SER2_RX", [(5.0, 19.5), (4.3, 19.5), (4.2, 19.4)]),
                     ("GPS_TX", [(5.0, 22.3), (4.7, 22.3), (4.65, 22.35), (3.87, 22.35), (3.47, 22.75)]), ("GPS_RX", [(5.0, 22.7), (4.6, 22.7), (4.37, 22.93), (4.1, 22.93)]),
                     ("GPS_EN", [(5.0, 23.1), (4.6, 23.1), (4.26, 23.44), (3.5, 23.44)]), ("LED_USER", [(5.0, 23.5), (4.6, 23.5), (4.18, 23.92)]),
                     ("IO_106", [(5.0, 23.9), (4.9, 23.9), (4.42, 24.38), (3.5, 24.38)]),
                     ("NRF_RST", [(8.0, 24.5), (8.0, 24.9), (7.88, 25.02), (7.88, 25.4)]), ("NRF_SWDIO", [(7.6, 24.5), (7.6, 25.0), (7.42, 25.18), (7.42, 25.95)]),
                     ("NRF_SWCLK", [(7.2, 24.5), (7.2, 24.9), (6.9, 25.2), (6.9, 25.3)]), ("I2C_SDA", [(6.4, 24.5), (6.4, 24.9), (6.27, 25.03), (6.27, 25.33)]),
                     ("I2C_SCL", [(6.0, 24.5), (6.0, 24.94), (5.81, 25.13), (5.81, 25.95)]), ("BUTTON", [(5.6, 24.5), (5.6, 24.85), (5.35, 25.1), (5.35, 25.3)])):
        path(net, 0.15, pts); FIXV.append([net, *pts[-1]])
    return o
FIXED = _fixed()
FIXED += [["VBUS", 11.4, 6.8, 11.4, 8.4, 0.6], ["GND", 10.48, 9.41, 9.95, 9.3, 0.2]]
# cruce de los pares duplicados del USB-C (A6/B6 y A7/B7)
FIXED += [["VBUS", 6.6, 6.8, 6.6, 7.5, 0.4], ["VBUS", 6.6, 7.5, 6.3, 7.85, 0.4]]
FIXED += [["USB_DM", 9.75, 6.8, 9.75, 7.7, 0.15], ["USB_DP", 8.25, 6.8, 8.25, 7.45, 0.15], ["USB_DP", 8.25, 7.45, 8.1, 7.7, 0.15]]
# Planos de potencia (red, capa, poligono): 0 = F.Cu, 1 = B.Cu, 2 = In2. Vistos desde arriba.
_bat_in = [(15.27, 7.4), (15.27, 4.55), (13.95, 4.55), (13.95, 2.9), (15.27, 2.9), (15.27, 0.75), (16.6, 0.75), (16.6, 1.95), (15.67, 2.65)]   # paso hasta B+ junto al anclaje del USB
POURS = [
 ("VBUS", 0, [(11.3, 8.1), (12.2, 8.1), (12.2, 10.0), (10.7, 11.9), (10.7, 13.3), (8.82, 13.3), (8.82, 12.2), (9.72, 11.75), (9.72, 9.88), (11.3, 9.88)]),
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
FIXED += [["GND", 5.8, 6.8, 5.3, 7.72, 0.25]]
CHGV += [["GND", 5.3, 7.72]]
NOPOUR = [(3.6, 14.07), (5.75, 14.07), (5.75, 14.24), (5.34, 14.24), (5.34, 15.4), (5.16, 15.4), (5.16, 14.24), (3.6, 14.24)]
KEEP = [2.7, 28.3, 9.2, 33.0]   # zona sin cobre de la antena (todas las capas)
