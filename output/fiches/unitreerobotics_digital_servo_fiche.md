---
## unitreerobotics/digital_servo
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide reference implementations for the Unitree J288/S288 digital servo communication protocol, enabling PC-based testing via Python and embedded STM32 integration without proprietary vendor tools.
**How it works:** The repository contains two independent implementations: a Python serial terminal (PC-based) for debugging and testing, and an STM32F413RGT6 Keil MDK project for embedded integration. Both follow the shared half-duplex TTL protocol (8N1, 6 Mbps) with 20-byte control packets and 26-byte feedback packets, documented in protocol.md. The STM32 target uses ARM Cortex-M4 with HAL driver integration.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs brushless joint actuators; the J288 and S288 digital servos are proprietary Unitree actuators used in their robot platforms (quadrupeds, humanoids, and robotic arms).
**Western equivalent:** None — no non-Chinese counterpart identified
**Maturity:** Active (★ 9, 3 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/digital_servo
---
