// SPDX-License-Identifier: MIT
#include "board.h"
#include "tusb.h"

// VID/PID de pruebas de pid.codes: vale para uso propio. Para repartir placas, pide un PID.
#define USB_VID 0x1209
#define USB_PID 0x0001

enum { ITF_CDC, ITF_CDC_DATA, ITF_DAP, ITF_COUNT };
enum { STR_LANG, STR_VENDOR, STR_PRODUCT, STR_SERIAL, STR_CDC, STR_DAP };
#define EP_CDC_NOTIF 0x81
#define EP_CDC_OUT   0x02
#define EP_CDC_IN    0x82
#define EP_DAP_OUT   0x03
#define EP_DAP_IN    0x83
#define VENDOR_MS    0x01
#define CONFIG_LEN   (TUD_CONFIG_DESC_LEN + TUD_CDC_DESC_LEN + TUD_VENDOR_DESC_LEN)

static tusb_desc_device_t const desc_device = {
    .bLength = sizeof(tusb_desc_device_t),
    .bDescriptorType = TUSB_DESC_DEVICE,
    .bcdUSB = 0x0210,               // con BOS, para que Windows use WinUSB sin instalar nada
    .bDeviceClass = TUSB_CLASS_MISC,
    .bDeviceSubClass = MISC_SUBCLASS_COMMON,
    .bDeviceProtocol = MISC_PROTOCOL_IAD,
    .bMaxPacketSize0 = CFG_TUD_ENDPOINT0_SIZE,
    .idVendor = USB_VID,
    .idProduct = USB_PID,
    .bcdDevice = 0x0100,
    .iManufacturer = STR_VENDOR,
    .iProduct = STR_PRODUCT,
    .iSerialNumber = STR_SERIAL,
    .bNumConfigurations = 1};

static uint8_t const desc_config[] = {
    TUD_CONFIG_DESCRIPTOR(1, ITF_COUNT, 0, CONFIG_LEN, 0, 500),   // 500 mA: la placa, la radio y la carga
    TUD_CDC_DESCRIPTOR(ITF_CDC, STR_CDC, EP_CDC_NOTIF, 8, EP_CDC_OUT, EP_CDC_IN, 64),
    TUD_VENDOR_DESCRIPTOR(ITF_DAP, STR_DAP, EP_DAP_OUT, EP_DAP_IN, 64)};

// Descriptores Microsoft OS 2.0: la interfaz DAP usa WinUSB, con el GUID que fija CMSIS-DAP
#define MS_FUNC_LEN (0x08 + 0x14 + 0x84)
#define MS_LEN      (0x0A + 0x08 + MS_FUNC_LEN)
#define U16C(c)     (c), 0
static uint8_t const desc_ms[] = {
    U16_TO_U8S_LE(0x000A), U16_TO_U8S_LE(MS_OS_20_SET_HEADER_DESCRIPTOR), U32_TO_U8S_LE(0x06030000), U16_TO_U8S_LE(MS_LEN),
    U16_TO_U8S_LE(0x0008), U16_TO_U8S_LE(MS_OS_20_SUBSET_HEADER_CONFIGURATION), 0, 0, U16_TO_U8S_LE(MS_LEN - 0x0A),
    U16_TO_U8S_LE(0x0008), U16_TO_U8S_LE(MS_OS_20_SUBSET_HEADER_FUNCTION), ITF_DAP, 0, U16_TO_U8S_LE(MS_FUNC_LEN),
    U16_TO_U8S_LE(0x0014), U16_TO_U8S_LE(MS_OS_20_FEATURE_COMPATBLE_ID), 'W', 'I', 'N', 'U', 'S', 'B', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    U16_TO_U8S_LE(0x0084), U16_TO_U8S_LE(MS_OS_20_FEATURE_REG_PROPERTY), U16_TO_U8S_LE(0x0007), U16_TO_U8S_LE(0x002A),
    U16C('D'), U16C('e'), U16C('v'), U16C('i'), U16C('c'), U16C('e'), U16C('I'), U16C('n'), U16C('t'), U16C('e'), U16C('r'),
    U16C('f'), U16C('a'), U16C('c'), U16C('e'), U16C('G'), U16C('U'), U16C('I'), U16C('D'), U16C('s'), 0, 0,
    U16_TO_U8S_LE(0x0050),
    U16C('{'), U16C('C'), U16C('D'), U16C('B'), U16C('3'), U16C('B'), U16C('5'), U16C('A'), U16C('D'), U16C('-'), U16C('2'),
    U16C('9'), U16C('3'), U16C('B'), U16C('-'), U16C('4'), U16C('6'), U16C('6'), U16C('3'), U16C('-'), U16C('A'), U16C('A'),
    U16C('3'), U16C('6'), U16C('-'), U16C('1'), U16C('A'), U16C('A'), U16C('E'), U16C('4'), U16C('6'), U16C('4'), U16C('6'),
    U16C('3'), U16C('7'), U16C('7'), U16C('6'), U16C('}'), 0, 0, 0, 0};
TU_VERIFY_STATIC(sizeof(desc_ms) == MS_LEN, "longitud MS OS 2.0");

static uint8_t const desc_bos[] = {
    TUD_BOS_DESCRIPTOR(TUD_BOS_DESC_LEN + TUD_BOS_MICROSOFT_OS_DESC_LEN, 1),
    TUD_BOS_MS_OS_20_DESCRIPTOR(MS_LEN, VENDOR_MS)};

uint8_t const *tud_descriptor_device_cb(void) { return (uint8_t const *)&desc_device; }
uint8_t const *tud_descriptor_configuration_cb(uint8_t index) { (void)index; return desc_config; }
uint8_t const *tud_descriptor_bos_cb(void) { return desc_bos; }

bool tud_vendor_control_xfer_cb(uint8_t rhport, uint8_t stage, tusb_control_request_t const *rq) {
  if (stage != CONTROL_STAGE_SETUP) return true;
  if (rq->bRequest == VENDOR_MS && rq->wIndex == 7) return tud_control_xfer(rhport, rq, (void *)(uintptr_t)desc_ms, sizeof(desc_ms));
  return false;
}

uint16_t const *tud_descriptor_string_cb(uint8_t index, uint16_t langid) {
  (void)langid;
  // Los programas reconocen la sonda por «CMSIS-DAP» en estos textos
  static char const *const text[] = {[STR_VENDOR] = "PM-nRF54L15", [STR_PRODUCT] = "PM-nRF54L15 CMSIS-DAP",
                                     [STR_CDC] = "PM-nRF54L15 UART", [STR_DAP] = "PM-nRF54L15 CMSIS-DAP v2"};
  static uint16_t out[1 + 32];
  uint32_t n = 0;
  if (index == STR_LANG) {
    out[1 + n++] = 0x0409;
  } else if (index == STR_SERIAL) {
    for (; n < 24u; n++) {          // identificador único de 96 bits
      uint8_t const b = ((uint8_t const *)UID_BASE)[n / 2u];
      out[1 + n] = (uint16_t)"0123456789ABCDEF"[(n & 1u) ? b & 15u : b >> 4];
    }
  } else if (index < TU_ARRAY_SIZE(text) && text[index]) {
    for (char const *s = text[index]; *s && n < 32u; n++) out[1 + n] = (uint8_t)*s++;
  } else {
    return NULL;
  }
  out[0] = (uint16_t)((TUSB_DESC_STRING << 8) | (2u * n + 2u));
  return out;
}
