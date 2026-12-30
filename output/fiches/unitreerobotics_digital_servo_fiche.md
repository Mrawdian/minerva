---
## unitreerobotics/digital_servo
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide reference implementations for controlling Unitree's J288/S288 brushless joint servo actuators over a half-duplex TTL bus, with both PC-based (Python) and embedded (STM32) communication examples.
**How it works:** The repository contains two independent implementations of the same communication protocol: a Python interactive serial terminal for testing and debugging on a PC, and an STM32F413RGT6 HAL-based Keil MDK project for embedded integration. The protocol uses half-duplex TTL at 6 Mbps with 20-byte control packets and 26-byte feedback packets, both with CRC32 checksums; fixed packet format and float-to-fixed conversion formulas are documented in `specs/protocol.md`. Bus IDs run from 0 to 15, 15 being the broadcast address. The code is provided for non-commercial research, education and DIY; commercial mass production needs Unitree's formal authorization.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures brushless servo actuators and robotic systems; this repository provides official communication examples for their J288/S288 digital servo product line.
**Western equivalent:** ROS motor driver interfaces (Open Robotics), Arduino/PlatformIO Motor Shield examples, STM32Cube servo motor examples (STMicroelectronics)
**Maturity:** Active (★ 9, 3 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/digital_servo
---
