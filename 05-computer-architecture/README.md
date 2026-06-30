# Project 5 — Computer Architecture

Assembles all the chips from projects 1–3 into the full Hack computer: a CPU, a memory system, and the top-level Computer chip that wires them together with the ROM.

## Files
- `CPU.hdl` — the central processing unit: decodes and executes Hack instructions
- `Memory.hdl` — the data memory (RAM, screen memory map, keyboard memory map)
- `Computer.hdl` — the complete computer: CPU + Memory + instruction ROM

## Running
Open `Computer.hdl` in the official Nand2Tetris **Hardware Simulator** and run a built-in `.tst` script (e.g. for `Mult.asm` or `Fill.asm` from project 4) to watch the whole machine execute a program.
