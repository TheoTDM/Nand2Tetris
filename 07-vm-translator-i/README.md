# Project 7 — VM Translator I: Stack Arithmetic

First half of a program (in Python) that translates programs written in the Nand2Tetris intermediate VM language into Hack assembly. This part handles stack arithmetic/logic commands and basic memory-access commands (`push`/`pop`).

## Files
- `Main.py` — entry point; drives the translation pipeline
- `Parser.py` — parses each VM command into its components
- `code_writer.py` — generates the corresponding Hack assembly for each VM command
- `VMtranslator` — shell wrapper so the project can be invoked as `./VMtranslator <file>.vm`
- `Makefile` — describes how to set up the `VMtranslator` executable
- `BasicTest`, `Pointer`, `SimpleAdd`, `Stack`, `Static` (`.vm` + reference `.asm`) — course-provided test programs

## Running
```sh
python3 Main.py BasicTest.vm
```
Compare the generated `.asm` against the official Nand2Tetris CPU Emulator's expected behavior for each test program.
