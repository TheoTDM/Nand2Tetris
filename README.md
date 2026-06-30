# NAND to Tetris

Solutions to all 11 projects from the [Nand to Tetris](https://www.nand2tetris.org/) course (*"Build a Modern Computer from First Principles: From Nand to Tetris"*, based on the book *The Elements of Computing Systems* by Nisan & Schocken).

By **Theodore Dai Maman** and **Alma Tamir**.

## About the course

The course's premise is to build a complete, working computer system from the ground up, in twelve stages, starting from a single logic gate (Nand) and ending with the ability to write and run a real program on the machine you built yourself. Every layer is built entirely out of the layer below it - nothing is taken for granted or imported from outside:

- **Hardware (projects 1–5):** starting from Nand, build the elementary logic gates, an ALU, memory chips (registers, RAM), and finally wire them all together into a full 16-bit CPU and computer — all in HDL, simulated chip by chip.
- **Machine language & low-level tooling (projects 4, 6):** write programs directly in Hack assembly, then build the **assembler** that translates assembly into the binary machine code the computer actually runs.
- **Virtual machine (projects 7–8):** build a **VM translator** that turns a stack-based intermediate language (similar in spirit to JVM/CLR bytecode) into Hack assembly — first stack arithmetic and memory access, then program flow and function calls.
- **Compiler (projects 10–11):** build a full **compiler** for Jack, a simple object-based high-level language, that parses `.jack` source and generates VM code directly.
- **An original program (project 9):** the one project with no fixed spec — write any program in Jack that exercises everything the platform can do.

By project 11, source code written in a real (if small) high-level language compiles all the way down, through every layer built in this repo, to gates made of Nand. Project 9 — the "Tetris" half of "Nand to Tetris" — is where that whole stack gets put to use for something fun, and it's the one project that's genuinely original: every student's stack of projects 1–8 and 10–11 converges on essentially the same correct solution (it's all driven by a strict spec, by design), but project 9 is wide open, so this is the part of the repo that's actually unique to its authors.

## 🚀 Rocket Escape — the finishing line

**Rocket Escape** is project 9: an original arcade game written from scratch in Jack, running on the very computer architecture built in projects 1–11. The player pilots a rocket through obstacles with progressively narrower gaps, collecting fuel tanks to stay alive and shields for temporary protection, while a live status bar tracks fuel and score.

<img width="1041" height="513" alt="image" src="https://github.com/user-attachments/assets/262f6c4b-3116-4540-8b22-da4c1cbdc9fb" />


Gameplay video: [[YouTube link here]](https://youtu.be/n4tQAXaZ_60)

See [`09-high-level-language/`](09-high-level-language/) for the full writeup, source, and a short gameplay clip.

## Projects

| # | Project | What it builds | Language |
|---|---------|-----------------|----------|
| 1 | [Boolean Logic](01-boolean-logic/) | Elementary logic gates (And, Or, Mux, DMux, ...) from Nand | HDL |
| 2 | [Boolean Arithmetic](02-boolean-arithmetic/) | Adders and the ALU | HDL |
| 3 | [Sequential Logic](03-sequential-logic/) | Flip-flops, registers, and RAM | HDL |
| 4 | [Machine Language](04-machine-language/) | Low-level programs in Hack assembly | Assembly |
| 5 | [Computer Architecture](05-computer-architecture/) | The CPU, Memory, and full Computer | HDL |
| 6 | [Assembler](06-assembler/) | Translates Hack assembly (.asm) into machine code (.hack) | Java |
| 7 | [VM Translator I](07-vm-translator-i/) | Stack arithmetic and memory-access VM commands → assembly | Python |
| 8 | [VM Translator II](08-vm-translator-ii/) | Program flow and function-call VM commands → assembly | Python |
| 9 | [High-Level Language](09-high-level-language/) | 🚀 **Rocket Escape** — an original game written in Jack | Jack |
| 10 | [Compiler I](10-compiler-i/) | Jack syntax analyzer (tokenizer + parser → XML) | Python |
| 11 | [Compiler II](11-compiler-ii/) | Full Jack compiler (syntax analysis + code generation → VM code) | Python |

Each folder contains the solution as it was submitted for grading, the course-provided test programs used to verify it, and its own README with run instructions.

## Running things

The official Nand2Tetris tool suite (hardware simulator, CPU emulator, VM emulator, text comparer) is **not** included in this repo — you can run it in the online IDE at [Nant 2 Tetris Online IDE](https://nand2tetris.github.io/web-ide/chip/) or download it from [nand2tetris.org](https://www.nand2tetris.org/software) to load `.hdl` files into the hardware simulator or run `.tst`/`.cmp` test scripts.

Projects 6-11 each ship with a small launcher script (`Assembler`, `VMtranslator`, `JackAnalyzer`, `JackCompiler`) and a `Makefile` describing how to wire it up for your own machine — see each project's README for specifics.
