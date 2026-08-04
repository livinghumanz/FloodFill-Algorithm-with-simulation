# User Guide

This guide covers the main ways to run, test, and interact with the project.

## 1. Running the C maze solver

### Prerequisites
- A C compiler such as GCC or Clang
- CMake

### Build
From the repository root:

```powershell
cmake -S . -B build
cmake --build build
```

### Run
```powershell
./build/MyCProject.exe
```

> On Windows, the executable may be named MyCProject.exe.

## 2. Running the web UI

The static UI can be opened directly in a browser or served from a local web server.

### Option A: simple static server
```powershell
python -m http.server 8000
```
Then open:

```text
http://localhost:8000/web/maze-vue/maze_static.html
```

### Option B: open the HTML file directly
You can also open the HTML file directly in a browser, though a local server is preferred for consistency.

## 3. Running the WebSocket test server

```powershell
python UISimulation/ws_test_server.py
```

This starts a local echo server on port 8765 and allows you to test UI/WebSocket interactions.

## 4. Running the simulator bridge

```powershell
python UISimulation/SimulationUI.py
```

The bridge expects a WebSocket server at ws://localhost:8765 by default. You can also pass a custom URL:

```powershell
python UISimulation/SimulationUI.py ws://localhost:8765
```

## 5. Typical workflow

1. Start the WebSocket server.
2. Open the maze UI in a browser.
3. Connect the UI to the server.
4. Start the simulator bridge.
5. Observe the exchanged messages and the UI updates.
