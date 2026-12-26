// SPDX-License-Identifier: MIT
// CMSIS-DAP v2 (bulk) como controlador propio de TinyUSB: un paquete USB es una orden,
// y las respuestas de 64 bytes no llevan paquete vacío detrás.
#include "DAP_config.h"
#include "DAP.h"
#include "tusb.h"
#include "device/usbd_pvt.h"

#define RESP_MAX 2200u              // peor caso de una sola orden mal formada (255 secuencias de 8 bytes)

static uint8_t ep_in, ep_out;
static uint8_t req[DAP_PACKET_COUNT][DAP_PACKET_SIZE] __attribute__((aligned(4)));
static uint8_t resp[DAP_PACKET_SIZE + RESP_MAX] __attribute__((aligned(4)));
static uint8_t head, tail;          // head - tail = órdenes en espera
static bool rx_armed;

void dap_init(void) { DAP_Setup(); }

static void arm_rx(void) {
  if (rx_armed || !ep_out || (uint8_t)(head - tail) >= DAP_PACKET_COUNT) return;
  rx_armed = usbd_edpt_xfer(0, ep_out, req[head % DAP_PACKET_COUNT], DAP_PACKET_SIZE);
}

// Como DAP_ExecuteCommand, pero sin salirse de los búferes con órdenes mal formadas
static uint32_t execute(uint8_t const *rq, uint8_t *rs) {
  uint32_t count = 1, in = 0, out = 0;
  if (rq[0] == ID_DAP_ExecuteCommands || rq[0] == ID_DAP_QueueCommands) {
    rs[0] = ID_DAP_ExecuteCommands;
    rs[1] = rq[1];
    count = rq[1];
    in = out = 2;
  }
  while (count-- && in < DAP_PACKET_SIZE && out < DAP_PACKET_SIZE) {
    uint8_t const *c = &rq[in];
    if (c[0] == ID_DAP_TransferBlock && (c[2] | (uint32_t)c[3] << 8) > DAP_PACKET_SIZE / 4u) {
      rs[out] = ID_DAP_Invalid;
      out++;
      break;
    }
    uint32_t const n = DAP_ProcessCommand(c, &rs[out]);
    in += n >> 16;
    out += n & 0xFFFFu;
  }
  return out > DAP_PACKET_SIZE ? DAP_PACKET_SIZE : out;
}

void dap_task(void) {
  if (head == tail || !tud_ready() || usbd_edpt_busy(0, ep_in)) return;
  uint32_t const n = execute(req[tail % DAP_PACKET_COUNT], resp);
  usbd_edpt_xfer(0, ep_in, resp, (uint16_t)n);
  tail++;
  arm_rx();
}

//--------------------------------------------------------------------+ controlador
static void drv_init(void) {}

static void drv_reset(uint8_t rhport) {
  (void)rhport;
  ep_in = ep_out = head = tail = 0;
  rx_armed = false;
  PORT_OFF();                       // suelta SWD y el reset si el PC se va a mitad de una sesión
  DAP_Setup();
}

static uint16_t drv_open(uint8_t rhport, tusb_desc_interface_t const *itf, uint16_t max_len) {
  uint16_t const len = sizeof(tusb_desc_interface_t) + 2 * sizeof(tusb_desc_endpoint_t);
  TU_VERIFY(itf->bInterfaceClass == TUSB_CLASS_VENDOR_SPECIFIC && itf->bNumEndpoints == 2 && max_len >= len, 0);
  TU_ASSERT(usbd_open_edpt_pair(rhport, tu_desc_next(itf), 2, TUSB_XFER_BULK, &ep_out, &ep_in), 0);
  arm_rx();
  return len;
}

static bool drv_control(uint8_t rhport, uint8_t stage, tusb_control_request_t const *request) {
  (void)rhport; (void)stage; (void)request;
  return false;
}

static bool drv_xfer(uint8_t rhport, uint8_t ep, xfer_result_t result, uint32_t len) {
  (void)rhport;
  if (ep != ep_out) return ep == ep_in;
  rx_armed = false;
  if (result == XFER_RESULT_SUCCESS && len) {
    uint8_t *r = req[head % DAP_PACKET_COUNT];
    memset(r + len, 0, DAP_PACKET_SIZE - len);     // nada de la orden anterior
    if (r[0] == ID_DAP_TransferAbort) DAP_TransferAbort = 1U;
    else head++;
  }
  arm_rx();
  return true;
}

usbd_class_driver_t const *usbd_app_driver_get_cb(uint8_t *count) {
  static usbd_class_driver_t const drv = {
      .name = "DAP", .init = drv_init, .reset = drv_reset, .open = drv_open,
      .control_xfer_cb = drv_control, .xfer_cb = drv_xfer};
  *count = 1;
  return &drv;
}
