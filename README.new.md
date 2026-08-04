# RaspRover Hackathon Project

RaspRover is a compact maze-navigation prototype that combines a C-based solver, a floodfill-style cost propagation algorithm, a browser-based maze UI, and a Python simulation/bridge layer. The project demonstrates how a robot can explore a maze, build wall knowledge, find a route to a goal, and interact with a visual interface or simulated environment.

## Project purpose

This repository is designed to show a complete maze-navigation workflow in a small, understandable codebase:

1. The C core tracks maze walls and the robot position.
2. A floodfill-inspired cost algorithm assigns costs to reachable cells from the goal.
3. The robot chooses the lowest-cost neighboring cell and moves toward the goal.
4. The browser UI and Python tools let you visualize and test the flow without needing hardware.

## Repository structure

```text
RaspRover_Hackathon/
├── CMakeLists.txt
├── main.c
├── maze.c
├── maze.h
├── costAlgorithm.c
├── costAlgorithm.h
├── Locomotion.c
├── Locomotion.h
├── queue.c
├── queue.h
├── requirements.txt
├── README.md
├── build/                  # generated CMake build output
├── Simulation/
│   ├── simulator.c
│   └── simulator.h
├── UISimulation/
│   ├── SimulationUI.py
│   └── ws_test_server.py
├── web/
│   └── maze-vue/
│       ├── maze_static.html
│       ├── package.json
│       ├── README.md
│       └── src/
│           ├── App.vue
│           ├── main.js
│           ├── styles.css
│           └── components/
│               └── Maze.vue
└── docs/
    ├── ARCHITECTURE.md
    ├── USER_GUIDE.md
    └── API_PROTOCOL.md
```

## File-by-file purpose

- [CMakeLists.txt](CMakeLists.txt) — build configuration for the C project.
- [main.c](main.c) — entry point of the solver. It initializes the maze, sets the start and goal, and runs the navigation loop.
- [maze.c](maze.c) and [maze.h](maze.h) — define the maze data model, wall states, directions, and neighbor logic.
- [costAlgorithm.c](costAlgorithm.c) and [costAlgorithm.h](costAlgorithm.h) — contain the standalone floodfill-style cost propagation logic and the next-cell selection logic.
- [Locomotion.c](Locomotion.c) and [Locomotion.h](Locomotion.h) — handle movement abstraction such as turn, go straight, and u-turn.
- [queue.c](queue.c) and [queue.h](queue.h) — implement the queue used by the cost propagation routine.
- [Simulation/simulator.c](Simulation/simulator.c) and [Simulation/simulator.h](Simulation/simulator.h) — provide simulation-based wall information.
- [UISimulation/SimulationUI.py](UISimulation/SimulationUI.py) — Python bridge for WebSocket and serial-style interactions.
- [UISimulation/ws_test_server.py](UISimulation/ws_test_server.py) — simple local WebSocket server for testing.
- [web/maze-vue/maze_static.html](web/maze-vue/maze_static.html) — browser maze UI for visualization and interaction.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — architecture notes.
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) — setup and user guidance.
- [docs/API_PROTOCOL.md](docs/API_PROTOCOL.md) — WebSocket/message protocol details.

## How the solver works

The core behavior is straightforward:

1. The maze is initialized with wall information.
2. The current position and goal are set.
3. The solver updates known walls based on sensor or simulated data.
4. The floodfill-style algorithm propagates costs outward from the goal.
5. The robot selects the neighboring cell with the lowest cost and moves there.
6. The process repeats until the goal is reached.

The floodfill logic is the central planning mechanism. It assigns a cost to each reachable cell based on its distance from the target so the robot can flow toward the goal.

## Simulation and UI components

### C core
The C code is the navigation engine. It is responsible for mapping the maze and choosing the next move.

### Simulation layer
The simulation layer is useful when you want to test the navigation logic without hardware. It provides wall information to the solver in a controlled way.

### Web UI
The browser-based UI lets you see the maze visually, edit walls or positions, and test the interaction with the software layer.

### Python bridge
The Python tools connect the UI and simulator concepts together for local testing and experimentation.

## Quick start

If you want to understand the project quickly, follow this path:

1. Read the file overview above to see where the solver, UI, and simulation pieces live.
2. Review [maze.h](maze.h) and [costAlgorithm.c](costAlgorithm.c) to understand the maze model and planning logic.
3. Open [main.c](main.c) to see how the full loop is wired together.
4. Launch the web UI and the simulation tools to see the system in motion.

## System flow

```text
User / UI / Simulator
        │
        ▼
   WebSocket / serial bridge
        │
        ▼
   Maze state + movement commands
        │
        ▼
   C solver
        │
        ├─ update walls
        ├─ propagate costs
        └─ choose next move
```

## How to use the project

### 1. C solver
The solver is built with CMake.

From the repository root:

```powershell
cmake -S . -B build
cmake --build build
```

The executable is then produced in the build output folder.

### 2. Web UI
Serve the web page locally:

```powershell
python -m http.server 8000
```

Then open:

```text
http://localhost:8000/web/maze-vue/maze_static.html
```

### 3. Python simulation tools
Install the Python dependency:

```powershell
python -m pip install -r requirements.txt
```

Then you can run the local test server and simulator scripts from the [UISimulation](UISimulation) folder.

## Notes

- The project is currently structured as a lightweight prototype and demonstration platform.
- The maze constants, directions, and wall states are defined in [maze.h](maze.h), which acts as the central data model.
- The main flow is driven from [main.c](main.c), while the cost-planning logic lives mainly in [costAlgorithm.c](costAlgorithm.c).
