---
## ByteDance/tangollvm
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 60/100
**Problem solved:** Enable LLVM compiler optimizations (LTO, PGO) and advanced code generation for Go binaries without introducing runtime LLVM dependencies. Provides Go-aware LLVM IR lowering, ABI handling, and GC support through a patched LLVM fork integrated into ByteDance's Tango Go distribution.
**How it works:** TangoLLVM is an LLVM monorepo fork (C++) that adds Go-specific passes and code generation: ABIInternal calling convention support, stack growth/morestack patterns, GC/statepoint utilities, and a minimal C API (llvm-c/TangoLLVM.h) consumed by Tango's Go compiler frontend. The pipeline lowers Go SSA to LLVM IR, compiles to ELF/MachO relocatable objects, and merges results with standard Go toolchain outputs. Build requires C++17 toolchain, CMake ≥3.20, and Ninja; currently targets native Linux/amd64.
**Chinese specificity:** Hosted on Gitee/GitHub by ByteDance; no particular Chinese specificity beyond the author.
**Western equivalent:** LLVM upstream (llvm.org), Go compiler backend optimizations in upstream gc, Cilk compiler extensions
**Maturity:** Active (updated 2026-11)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/ByteDance/tangollvm
---
