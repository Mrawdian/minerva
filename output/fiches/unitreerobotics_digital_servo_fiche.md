---
## unitreerobotics/digital_servo
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide reference implementations (Python and STM32 firmware) for controlling Unitree J288/S288 brushless joint servos over a half-duplex TTL serial bus, eliminating the need to reverse-engineer the proprietary communication protocol.
**How it works:** The repository contains two independent implementations of the same servo control protocol: a Python module with a serial terminal for PC-based testing and debugging, and an STM32F413RGT6 HAL-based firmware project (Keil MDK) for embedded integration. Both share a protocol specification (8N1, 6 Mbps half-duplex TTL, 20-byte control packets with CRC32) documented in specs/protocol.md. The protocol defines packet headers, mode fields, parameter encoding with fixed-point conversion, and a gear ratio of 288.35:1.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go1, Go2, B1, B2), humanoids (H1, G1), and the Z1 arm with proprietary brushless joint servos; this repository provides official communication examples for integration with their J288/S288 digital servo actuators.
**Western equivalent:** Dynamixel Protocol Library (ROBOTIS), Arduino stepper/servo driver examples (Arduino), ROS control stack with hardware_interface abstractions (Open Robotics)
**Maturity:** Active (★ 9, 3 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/digital_servo
---
