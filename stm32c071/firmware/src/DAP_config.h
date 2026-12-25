// SPDX-License-Identifier: MIT
// Configuración de CMSIS-DAP para esta placa: solo SWD, sin LED, sin SWO.
#ifndef __DAP_CONFIG_H__
#define __DAP_CONFIG_H__
#include "board.h"

#define CPU_CLOCK               CPU_HZ
#define IO_PORT_WRITE_CYCLES    1U       // Cortex-M0+ con GPIO en el bus rápido
#define DAP_SWD                 1
#define DAP_JTAG                0
#define DAP_JTAG_DEV_CNT        0U
#define DAP_DEFAULT_PORT        1U
#define DAP_DEFAULT_SWJ_CLOCK   1000000U
#define DAP_PACKET_SIZE         64U
#define DAP_PACKET_COUNT        4U       // potencia de 2
#define SWO_UART                0
#define SWO_UART_MAX_BAUDRATE   0U
#define SWO_MANCHESTER          0
#define SWO_BUFFER_SIZE         64U
#define SWO_STREAM              0
#define TIMESTAMP_CLOCK         1000000U // TIM2
#define TARGET_DEVICE_FIXED     0

__STATIC_INLINE uint8_t DAP_GetVendorString(char *str) { (void)str; return 0U; }   // 0: los da el USB
__STATIC_INLINE uint8_t DAP_GetProductString(char *str) { (void)str; return 0U; }
__STATIC_INLINE uint8_t DAP_GetSerNumString(char *str) { (void)str; return 0U; }

#define SWDIO_BIT (1U << PIN_SWDIO)
#define SWCLK_BIT (1U << PIN_SWCLK)

__STATIC_INLINE void PORT_JTAG_SETUP(void) {}

__STATIC_INLINE void PORT_SWD_SETUP(void) {
  nrf_reset(false);
  GPIOA->BSRR = SWDIO_BIT | SWCLK_BIT;
  GPIOA->OSPEEDR |= (2U << (2U * PIN_SWDIO)) | (2U << (2U * PIN_SWCLK));
  pin_mode(GPIOA, PIN_SWCLK, MODE_OUT);
  pin_mode(GPIOA, PIN_SWDIO, MODE_OUT);
}

// En alta impedancia, para poder usar una sonda externa en los pads
__STATIC_INLINE void PORT_OFF(void) {
  pin_mode(GPIOA, PIN_SWDIO, MODE_ANALOG);
  pin_mode(GPIOA, PIN_SWCLK, MODE_ANALOG);
  nrf_reset(false);
}

__STATIC_FORCEINLINE uint32_t PIN_SWCLK_TCK_IN(void) { return (GPIOA->IDR >> PIN_SWCLK) & 1U; }
__STATIC_FORCEINLINE void PIN_SWCLK_TCK_SET(void) { GPIOA->BSRR = SWCLK_BIT; }
__STATIC_FORCEINLINE void PIN_SWCLK_TCK_CLR(void) { GPIOA->BRR = SWCLK_BIT; }
__STATIC_FORCEINLINE uint32_t PIN_SWDIO_TMS_IN(void) { return (GPIOA->IDR >> PIN_SWDIO) & 1U; }
__STATIC_FORCEINLINE void PIN_SWDIO_TMS_SET(void) { GPIOA->BSRR = SWDIO_BIT; }
__STATIC_FORCEINLINE void PIN_SWDIO_TMS_CLR(void) { GPIOA->BRR = SWDIO_BIT; }
__STATIC_FORCEINLINE uint32_t PIN_SWDIO_IN(void) { return (GPIOA->IDR >> PIN_SWDIO) & 1U; }
__STATIC_FORCEINLINE void PIN_SWDIO_OUT(uint32_t bit) { GPIOA->BSRR = (bit & 1U) ? SWDIO_BIT : SWDIO_BIT << 16; }
__STATIC_FORCEINLINE void PIN_SWDIO_OUT_ENABLE(void) { pin_mode(GPIOA, PIN_SWDIO, MODE_OUT); }
__STATIC_FORCEINLINE void PIN_SWDIO_OUT_DISABLE(void) { pin_mode(GPIOA, PIN_SWDIO, MODE_IN); }

__STATIC_FORCEINLINE uint32_t PIN_TDI_IN(void) { return 0U; }
__STATIC_FORCEINLINE void PIN_TDI_OUT(uint32_t bit) { (void)bit; }
__STATIC_FORCEINLINE uint32_t PIN_TDO_IN(void) { return 0U; }
__STATIC_FORCEINLINE uint32_t PIN_nTRST_IN(void) { return 0U; }
__STATIC_FORCEINLINE void PIN_nTRST_OUT(uint32_t bit) { (void)bit; }
__STATIC_FORCEINLINE uint32_t PIN_nRESET_IN(void) { return (GPIOB->IDR >> PIN_NRST) & 1U; }
__STATIC_FORCEINLINE void PIN_nRESET_OUT(uint32_t bit) { nrf_reset(!(bit & 1U)); }

__STATIC_INLINE void LED_CONNECTED_OUT(uint32_t bit) { (void)bit; }
__STATIC_INLINE void LED_RUNNING_OUT(uint32_t bit) { (void)bit; }
__STATIC_INLINE uint32_t TIMESTAMP_GET(void) { return TIM2->CNT; }
__STATIC_INLINE void DAP_SETUP(void) {}   // los pines ya están en alta impedancia al arrancar
__STATIC_INLINE uint8_t RESET_TARGET(void) { return 0U; }

#endif
