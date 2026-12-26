// SPDX-License-Identifier: MIT
// Pines y funciones comunes. Los pines salen de ../../tools/design.py (U2).
#pragma once
#include <stdbool.h>
#include <stdint.h>
#include "stm32c0xx.h"

#define CPU_HZ        48000000u

#define PIN_VBUS      0u   // PA0: detección de USB (WKUP1)
#define PIN_SWDIO     2u   // PA2: SWDIO del nRF
#define PIN_SWCLK     3u   // PA3: SWCLK del nRF
#define PIN_TX        6u   // PB6: USART1_TX -> RX del nRF
#define PIN_RX        7u   // PB7: USART1_RX <- TX del nRF
#define PIN_NRST      8u   // PB8: nRESET del nRF, en drenador abierto

// Velocidades del puerto serie que no son velocidades: al cerrar el puerto piden una acción
#define BAUD_NRF_DFU  1200u  // doble reset: el cargador del nRF entra en DFU
#define BAUD_STM_DFU  1234u  // este STM32 reinicia en su propio DFU

static inline void pin_mode(GPIO_TypeDef *port, uint32_t pin, uint32_t mode) {
  port->MODER = (port->MODER & ~(3u << (2u * pin))) | (mode << (2u * pin));
}
enum { MODE_IN = 0, MODE_OUT = 1, MODE_AF = 2, MODE_ANALOG = 3 };

static inline bool vbus_present(void) { return (GPIOA->IDR >> PIN_VBUS) & 1u; }
static inline void nrf_reset(bool assert) { GPIOB->BSRR = assert ? (1u << (PIN_NRST + 16)) : (1u << PIN_NRST); }

uint32_t millis(void);
void reboot_to_dfu(void);        // no vuelve

void uart_init(void);
void uart_task(void);
void nrf_task(void);             // secuencia de doble reset
void dap_init(void);
void dap_task(void);
