# Maze Vue Frontend

This folder contains the browser-based maze visualization UI for the RaspRover project.

## What is included

- A static HTML maze demo for quick local testing
- A Vue-based prototype for future UI extension
- Controls for editing, viewing, and interacting with the maze layout

## Run the static demo

From the repository root:

```powershell
python -m http.server 8000
```

Then open:

```text
http://localhost:8000/web/maze-vue/maze_static.html
```

## Run the Vue prototype

```bash
cd web/maze-vue
npm install
npm run dev
```

## Controls

- Arrow keys: move and rotate the bot
- Left-click canvas: set the start position
- Right-click canvas: set the goal position
- Top inputs: configure grid size and start/end coordinates before generating a new layout

## Notes

This frontend is intentionally lightweight and designed for demonstration, testing, and protocol validation. It can later be expanded into a richer product UI if needed.
