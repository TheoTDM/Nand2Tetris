# Project 10 — Compiler I: Syntax Analysis

First half of a full Jack compiler (in Python): a tokenizer and a recursive-descent parser that together turn `.jack` source files into an XML parse tree. No code generation yet — that's project 11.

## Files
- `Main.py` — entry point; drives the analysis pipeline
- `JackTokenizer.py` — breaks Jack source into a stream of tokens
- `CompilationEngine.py` — recursive-descent parser; emits the XML parse tree
- `JackAnalyzer` — shell wrapper so the project can be invoked as `./JackAnalyzer <file-or-dir>`
- `Makefile` — describes how to set up the `JackAnalyzer` executable
- `10/` — course-provided sample Jack programs (`10ArrayTest`, `10ExpressionLessSquare`, `10Square`) with their expected `.xml` output, used to verify the parser

## Running
```sh
python3 Main.py 10/10Square
```
Compare the generated `.xml` against the reference files in the same folder.
