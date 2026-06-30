# Project 8 — VM Translator II: Program Control

Second half of the VM translator, extending project 7 with program-flow commands (`label`, `goto`, `if-goto`) and function-call commands (`function`, `call`, `return`), completing a full VM-to-Hack-assembly translator.

## Files
- `Main.py` — entry point; drives the translation pipeline
- `Parser.py` — parses each VM command into its components
- `code_writer.py` — generates Hack assembly for arithmetic, memory, branching, and function commands
- `VMtranslator` — shell wrapper so the project can be invoked as `./VMtranslator <file-or-dir>`
- `Makefile` — describes how to set up the `VMtranslator` executable
- `FibonacciElement/`, `NestedCall/`, `StaticsTest/` — course-provided multi-file VM test programs, each with a `.tst`/`.cmp` pair for verification in the CPU Emulator

## Running
```sh
python3 Main.py FibonacciElement
```
Then load the generated `.asm` into the official Nand2Tetris CPU Emulator and run the matching `.tst` script, comparing against `.cmp`.
