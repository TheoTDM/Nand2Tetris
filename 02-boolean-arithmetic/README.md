# Project 2 — Boolean Arithmetic

Builds the chip that does all the arithmetic in the Hack computer: the ALU (Arithmetic Logic Unit), on top of binary adders built in project 1's gates.

## Files
- `HalfAdder.hdl`, `FullAdder.hdl` — single-bit adders
- `Add16.hdl` — 16-bit adder
- `Inc16.hdl` — 16-bit incrementer
- `ALU.hdl` — the full Hack ALU: given two 16-bit inputs and 6 control bits, computes one of 18 arithmetic/logical functions plus the `zr`/`ng` status outputs

## Running
Open any `.hdl` file in the official Nand2Tetris **Hardware Simulator** and run the matching `.tst` script from the course materials (not included here).
