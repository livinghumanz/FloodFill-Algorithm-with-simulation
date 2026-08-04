# Architecture Overview

This repository combines a maze-solving C program with a browser-based maze UI and a Python-based simulator bridge.

## Components

### 1. Core maze solver (C)
The main solver is implemented in the C sources at the repository root:

- main.c: entry point and high-level flow
- maze.c / maze.h: maze state, wall state, and direction handling
- costAlgorithm.c / costAlgorithm.h: cost propagation and next-cell selection
- Locomotion.c / Locomotion.h: motion APIs and movement logic

The solver initializes the maze wall map, explores the environment, propagates costs from the goal, and then selects the next move toward the target cell.

### 2. Simulation layer
The simulation layer is under Simulation/ and provides a wall lookup used by the C code when simulation mode is enabled.

- Simulation/simulator.c
- Simulation/simulator.h
- Simulation/INCLUDE_WALLS.h

### 3. Web UI
The browser-based UI lives in web/maze-vue/ and is intended for visualization and interaction.

- web/maze-vue/maze_static.html: single-file static HTML demo
- web/maze-vue/src: Vue-based prototype components

### 4. Python bridge and test tools
The Python utilities under UISimulation support local testing and bridging:

- UISimulation/SimulationUI.py: serial/WebSocket bridge
- UISimulation/ws_test_server.py: local echo/test server

## Runtime Flow

1. The C program initializes the maze and current position.
2. It uses wall information to update the internal maze map.
3. It propagates costs from the goal.
4. It selects the next neighbor with the lowest known cost.
5. It issues motion instructions and repeats until the goal is reached.

## Design Notes

- The project is currently designed as a lightweight prototype and demonstration platform.
- The web UI is intentionally self-contained and easy to run without a build step.
- The simulator bridge helps test the UI protocol without requiring hardware.
