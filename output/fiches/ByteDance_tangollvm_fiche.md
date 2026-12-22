---
## ByteDance/tangollvm
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 60/100
**Problem solved:** Enable LLVM-based optimizations (LTO, PGO) for Go compilation by providing an LLVM fork with Go-specific ABIInternal calling conventions, GC/statepoint support, and runtime call patterns. This bridges ByteDance's Tango Go distribution with LLVM's compiler infrastructure.
**How it works:** TangoLLVM is a fork of the upstream LLVM monorepo with Go-oriented enhancements: Go ABIInternal calling convention support in CodeGen, Go runtime utilities (stack growth, write barriers), GC/statepoint passes, and a small C API (llvm-c/TangoLLVM.h) consumed by the Tango Go frontend. The pipeline lowers Go SSA to LLVM IR, compiles to ELF/MachO relocatable objects, then merges with standard Go toolchain outputs. Written in C++ (LLVM standard); requires CMake ≥3.20, Ninja, and a C++17 toolchain; currently targets native Linux/x86-64.
**Chinese specificity:** ByteDance (Beijing), a major Chinese internet company, developed this as the LLVM backbone of Tango, its enhanced Go distribution. The project targets integration with ByteDance's internal Go compiler and toolchain infrastructure.
**Western equivalent:** LLVM (LLVM Foundation), Go compiler upstream (Google)
**Maturity:** Active (updated 2026-11)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/ByteDance/tangollvm
---
