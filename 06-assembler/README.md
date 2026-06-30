# Project 6 — Assembler

A program (in Java) that translates Hack assembly programs (`.asm`) into Hack binary machine code (`.hack`), resolving labels and symbols along the way.

## Files
- `Main.java` — entry point; drives the translation pipeline
- `Parser.java` — parses each assembly instruction into its components
- `Code.java` — translates assembly mnemonics into their binary representations
- `SymbolTable.java` — keeps track of labels and variable symbols
- `Assembler` — shell wrapper so the project can be invoked as `./Assembler <file>.asm`
- `Makefile` — describes how to compile the Java sources into the `Assembler` executable
- `tests/` — course-provided sample `.asm` programs (`Add`, `Max`, `MaxL`, `Pong`, `PongL`, `Rect`, `RectL`) used to verify the assembler's output

## Running
```sh
make
./Assembler tests/Add.asm
```
This produces `tests/Add.hack`, which can be compared against the expected output in the official Nand2Tetris CPU Emulator.
