# Project 1 — Boolean Logic

Implements the elementary logic gates of the Hack platform out of nothing but the primitive `Nand` gate, using the HDL (Hardware Description Language) supplied by the course.

## Files
- `Not.hdl`, `And.hdl`, `Or.hdl`, `Xor.hdl` — single-bit gates
- `Mux.hdl`, `DMux.hdl` — single-bit multiplexer / demultiplexer
- `Not16.hdl`, `And16.hdl`, `Or16.hdl`, `Mux16.hdl` — 16-bit (bus) versions
- `Or8Way.hdl` — 8-way Or
- `Mux4Way16.hdl`, `Mux8Way16.hdl`, `DMux4Way.hdl`, `DMux8Way.hdl` — multi-way selectors

## Running
Open any `.hdl` file in the official Nand2Tetris **Hardware Simulator** and run the matching `.tst` script from the course materials (not included here) to verify it against the expected truth table.
