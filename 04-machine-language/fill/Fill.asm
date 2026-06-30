// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

(LOOP)
    // index i = 0
    @i
    M=0
    // if(KBD==0) go to TURNWHITE else TURNBLACK
    @KBD
    D=M
    @TURNWHITE
    D;JEQ 
    @TURNBLACK
    0;JMP
(TURNWHITE)
    // if (i==8192) goto LOOP (finished turning screen)
    @8192
    D=A
    @i
    D=D-M
    @LOOP
    D;JEQ
    // turnes each register to white 
    @SCREEN
    D=A
    @i
    D=D+M
    A=D
    M=0
    // i = i + 1
    @i
    M=M+1
    @TURNWHITE
    0;JMP

(TURNBLACK)
    // if (i==8192) goto LOOP (finished turning screen)
    @8192
    D=A
    @i
    D=D-M
    @LOOP
    D;JEQ
    // turnes each register to black
    @SCREEN
    D=A
    @i
    D=D+M
    A=D
    M=-1
    // i = i + 1
    @i
    M=M+1
    @TURNBLACK
    0;JMP


    







