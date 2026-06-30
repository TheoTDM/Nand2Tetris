# Project 9 — High-Level Language: Rocket Escape

This is the course's "free" project: after ten projects of strictly-specified hardware and tools, project 9 asks for an *original* program written in Jack, with no constraints beyond what the language and the Hack platform can do. **Rocket Escape** is that program — a complete, original arcade game, design and all.

![Rocket Escape screenshot](screenshot.png)

Gameplay video: [YouTube link here]

## Concept

Rocket Escape is a thrilling avoidance game, where the player's goal is to navigate the rocket safely through narrowing gaps between obstacles, while collecting fuel tanks to keep the fuel level up. Along the way, the player can collect shields to protect against collisions. A dynamic, moving status bar at the bottom of the screen keeps the player updated on remaining fuel and shield levels — so they can stay focused on the game without taking their eyes off the rocket — as the challenge increases.

## Architecture

- **`RocketEscapeGame.jack`** — manages the game's overall logic:
  - *Core game loop*: handles input processing, game-state updates, and drawing every frame through `run()`.
  - *Fuel tanks*: spawned at random positions between obstacles, move downward until they collide with the rocket or leave the screen. Collecting one increases the rocket's fuel; running out of fuel ends the game.
  - *Shields*: spawned and moved the same way as fuel tanks. Collecting one grants the rocket temporary invincibility against obstacle collisions.
  - *Collision detection*: checks the rocket against obstacles, accounting for the rocket's size.
  - *Difficulty progression*: the game gets harder over time by gradually narrowing the gap between obstacles.
- **`Rocket.jack`** — the player-controlled rocket: position, horizontal movement, visual representation, and the shield's visual effect when active.
- **`Obstacle.jack`** — creates and manages the barriers the rocket must navigate through, including their vertical scrolling and the dynamically generated gaps the rocket must fly through.
- **`Shield.jack`** — the collectible shield power-up: vertical movement, collision/interaction with the rocket, and its visuals.
- **`FuelTank.jack`** — the collectible fuel power-up: position, size, movement, and collision detection with the rocket.
- **`StatusBar.jack`** — displays score, fuel level, and shield status, refreshed in real time as the game state changes.

## Motivation

From the original design writeup: the goal was an original game that would also relate to the authors' reality — hence rockets. Starting from the simple concept of guiding a rocket through obstacles, the project layered on features to make it more of a genuine challenge to both build and play: a shrinking obstacle gap as a difficulty curve, fuel tanks that make survival a constant resource-management problem, and shields that add a moment-to-moment risk/reward decision.

## Files
- `Main.jack` — entry point
- `RocketEscapeGame.jack` — main game loop and state
- `Rocket.jack` — the player-controlled rocket
- `Obstacle.jack` — obstacles the rocket must dodge
- `FuelTank.jack` — collectible fuel pickups
- `Shield.jack` — shield power-up
- `StatusBar.jack` — on-screen score/fuel HUD
- `Rocket Escape.pdf` — original design writeup (concept, architecture, motivation)
- `screenshot.png` — in-game screenshot
- `fueltank.mov` — short gameplay clip showing the fuel tank mechanic

## Running
Compile the `.jack` files with the official Nand2Tetris **Jack Compiler** (or with the compiler built in [project 11](../11-compiler-ii/)) and run the resulting `.vm` files in the **VM Emulator**.
