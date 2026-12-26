// SPDX-License-Identifier: MIT
// Puente CDC <-> USART1 (consola del nRF) y secuencias pedidas por el puerto serie.
#include "board.h"
#include "tusb.h"

#define RX_SIZE 2048u               // potencia de 2; 178 ms a 115200
#define TX_SIZE 256u
#define DMAMUX_USART1_RX 50u
#define DMAMUX_USART1_TX 51u

static uint8_t rx_buf[RX_SIZE], tx_buf[TX_SIZE];
static uint32_t rx_tail;
static cdc_line_coding_t line = {115200, 0, 0, 8};
static bool line_pending, dtr_last;
static uint8_t reset_step;          // 0 = parado
static uint32_t reset_at;

static void usart_config(void) {
  uint32_t div = (CPU_HZ + line.bit_rate / 2u) / (line.bit_rate ? line.bit_rate : 1u);
  if (div < 16u) div = 16u;         // 3 Mbaudios como máximo
  if (div > 0xFFFFu) div = 0xFFFFu; // 733 baudios como mínimo

  uint32_t cr1 = USART_CR1_FIFOEN | USART_CR1_TE | USART_CR1_RE;
  uint32_t bits = line.data_bits == 7u ? 7u : 8u;
  if (line.parity == 1u || line.parity == 2u) {   // 1 impar, 2 par; marca y espacio no existen aquí
    cr1 |= USART_CR1_PCE | (line.parity == 1u ? USART_CR1_PS : 0u);
    bits++;
  }
  if (bits == 9u) cr1 |= USART_CR1_M0;
  if (bits == 7u) cr1 |= USART_CR1_M1;

  USART1->CR1 = 0;
  USART1->BRR = div;
  USART1->CR2 = line.stop_bits == 2u ? USART_CR2_STOP_1 : line.stop_bits == 1u ? (USART_CR2_STOP_1 | USART_CR2_STOP_0) : 0u;
  USART1->CR3 = USART_CR3_DMAR | USART_CR3_DMAT | USART_CR3_OVRDIS;
  USART1->CR1 = cr1;
  USART1->CR1 = cr1 | USART_CR1_UE;
}

void uart_init(void) {
  // PB6 y PB7 en AF0. RX con pull-up: el nRF la deja al aire mientras está en reset
  GPIOB->AFR[0] &= ~((0xFu << (4u * PIN_TX)) | (0xFu << (4u * PIN_RX)));
  GPIOB->PUPDR = (GPIOB->PUPDR & ~(3u << (2u * PIN_RX))) | (1u << (2u * PIN_RX));

  DMAMUX1_Channel0->CCR = DMAMUX_USART1_RX;
  DMA1_Channel1->CPAR = (uint32_t)&USART1->RDR;
  DMA1_Channel1->CMAR = (uint32_t)rx_buf;
  DMA1_Channel1->CNDTR = RX_SIZE;
  DMA1_Channel1->CCR = DMA_CCR_MINC | DMA_CCR_CIRC | DMA_CCR_PL_1 | DMA_CCR_EN;

  DMAMUX1_Channel1->CCR = DMAMUX_USART1_TX;
  DMA1_Channel2->CPAR = (uint32_t)&USART1->TDR;
  DMA1_Channel2->CMAR = (uint32_t)tx_buf;

  usart_config();
  pin_mode(GPIOB, PIN_TX, MODE_AF);
  pin_mode(GPIOB, PIN_RX, MODE_AF);
}

void uart_task(void) {
  // nRF -> PC
  uint32_t head = (RX_SIZE - DMA1_Channel1->CNDTR) & (RX_SIZE - 1u);
  if (head != rx_tail) {
    uint32_t n = (head > rx_tail ? head : RX_SIZE) - rx_tail;
    if (tud_cdc_connected()) {
      uint32_t room = tud_cdc_write_available();
      if (n > room) n = room;
      if (n) tud_cdc_write(&rx_buf[rx_tail], n);
    }                               // sin nadie escuchando, se descarta
    rx_tail = (rx_tail + n) & (RX_SIZE - 1u);
  }
  tud_cdc_write_flush();

  // PC -> nRF
  bool tx_idle = DMA1_Channel2->CNDTR == 0u;
  if (line_pending) {
    // cambiar de velocidad solo cuando ha salido el último byte
    if (tx_idle && (USART1->ISR & USART_ISR_TC)) {
      line_pending = false;
      usart_config();
    }
  } else if (tx_idle) {
    uint32_t n = tud_cdc_available() ? tud_cdc_read(tx_buf, TX_SIZE) : 0u;
    if (n) {
      DMA1_Channel2->CCR = 0;
      DMA1_Channel2->CNDTR = n;
      DMA1_Channel2->CCR = DMA_CCR_DIR | DMA_CCR_MINC | DMA_CCR_EN;
    }
  }
}

// El cargador del nRF entra en DFU con dos resets en menos de 500 ms
void nrf_task(void) {
  static uint8_t const wait_ms[] = {0, 20, 150, 20};
  if (!reset_step || millis() - reset_at < wait_ms[reset_step]) return;
  reset_at = millis();
  switch (reset_step++) {
    case 1: nrf_reset(false); break;
    case 2: nrf_reset(true); break;
    default: nrf_reset(false); reset_step = 0; break;
  }
}

//--------------------------------------------------------------------+ TinyUSB
void tud_cdc_line_coding_cb(uint8_t itf, cdc_line_coding_t const *coding) {
  (void)itf;
  line = *coding;
  if (line.bit_rate != BAUD_NRF_DFU && line.bit_rate != BAUD_STM_DFU) line_pending = true;
}

void tud_cdc_line_state_cb(uint8_t itf, bool dtr, bool rts) {
  (void)itf;
  (void)rts;                        // DTR y RTS no tocan el reset: abrir la consola no reinicia el nRF
  bool const closed = dtr_last && !dtr;
  dtr_last = dtr;
  if (!closed) return;
  if (line.bit_rate == BAUD_STM_DFU) reboot_to_dfu();
  if (line.bit_rate == BAUD_NRF_DFU && !reset_step) {
    nrf_reset(true);
    reset_at = millis();
    reset_step = 1;
  }
}
