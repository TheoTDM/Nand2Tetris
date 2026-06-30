# Project 11 — Compiler II: Code Generation

Completes the Jack compiler from project 10: the parser now emits Hack VM code directly, using a symbol table to resolve variables and a VM writer to emit instructions, turning a full `.jack` program into runnable VM code.

## Files
- `Main.py` — entry point; drives the compilation pipeline
- `JackTokenizer.py` — breaks Jack source into a stream of tokens
- `CompilationEngine.py` — recursive-descent parser; emits VM code instead of XML
- `SymbolTable.py` — tracks class- and subroutine-level variable scopes
- `VMWriter.py` — emits VM commands
- `JackCompiler` — shell wrapper so the project can be invoked as `./JackCompiler <file-or-dir>`
- `Makefile` — describes how to set up the `JackCompiler` executable
- `Average/`, `ComplexArrays/`, `ConvertToBin/`, `Seven/`, `Square/`, `pong/` — course-provided sample Jack programs used to verify the compiler, each with its compiled `.vm` reference output

## Running
```sh
python3 Main.py Average
```
Run the generated `.vm` files in the official Nand2Tetris **VM Emulator** to see the program execute, or compile/run [project 9](../09-high-level-language/)'s Rocket Escape game with this compiler.
