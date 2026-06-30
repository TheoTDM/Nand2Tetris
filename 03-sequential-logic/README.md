# Project 3 — Sequential Logic

Builds the Hack platform's memory devices, starting from a single clocked DFF (data flip-flop) primitive and working up to the full 16K-word RAM. Split into the two parts the course grades separately.

## Part `a/` — Bit, Register, small RAM
- `Bit.hdl` — 1-bit register
- `Register.hdl` — 16-bit register
- `RAM8.hdl`, `RAM64.hdl` — small RAM units built from registers
- `PC.hdl` — the program counter

## Part `b/` — larger RAM
- `RAM512.hdl`, `RAM4K.hdl`, `RAM16K.hdl` — built recursively from the smaller RAM units in `a/`

## Running
Open any `.hdl` file in the official Nand2Tetris **Hardware Simulator** and run the matching `.tst` script from the course materials (not included here).
