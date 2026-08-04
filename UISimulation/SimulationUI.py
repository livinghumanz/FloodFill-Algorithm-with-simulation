'''
import asyncio
import json
import websockets

# Simple WebSocket simulator for maze UI testing.
# Usage: python UISimulation/SimulationUI.py [ws://host:port]

HOST = "ws://localhost:8765"

async def send_command(ws, command):
    payload = json.dumps(command)
    print(f"Sending: {payload}")
    await ws.send(payload)
    response = await ws.recv()
    print(f"Received: {response}")

async def run_client(uri):
    async with websockets.connect(uri) as websocket:
        print(f"Connected to {uri}")

        # Example startup commands. Customize as needed.
        commands = [
            {"type": "ping"},
            {"type": "maze_request"},
            {"type": "robot_init", "r": 0, "c": 0, "dir": 0},
            {"cmd": "move", "action": "forward"},
        ]

        for command in commands:
            await send_command(websocket, command)
            await asyncio.sleep(0.2)

        print("Simulator finished sending commands.")

if __name__ == "__main__":
    import sys

    uri = sys.argv[1] if len(sys.argv) > 1 else HOST
    try:
        asyncio.run(run_client(uri))
    except KeyboardInterrupt:
        print("Simulator stopped by user.")
    except Exception as exc:
        print(f"Error: {exc}")

'''

'''
import serial
ser = serial.Serial(
    "COM7",
    115200,
    timeout=1
)

while True:
    
    #  Write to stm32 serial
    cmd = input("> ")
    ser.write((cmd + "\n").encode())
    print("Send", cmd)
    

    # Read data from serial
    line = ser.readline()
    if line:
        print(line.decode(errors="ignore"))

'''

import asyncio
import json
import serial
import websockets

# -----------------------------
# Configuration
# -----------------------------

WS_SERVER = "ws://localhost:8765"

SERIAL_PORT = "COM7"  # Change as required
BAUDRATE = 115200

ser = serial.Serial(
    SERIAL_PORT,
    BAUDRATE,
    timeout=0.1
)

# -----------------------------
# Helper Functions
# -----------------------------

def get_current_cell(state):
    """
    Finds the wall information corresponding
    to the robot's current position.

    Cell format:
    [row,col,north,east,south,west]
    """

    row = state["bot"]["r"]
    col = state["bot"]["c"]

    for cell in state["walls"]:
        if cell[0] == row and cell[1] == col:
            return cell

    return None


# -----------------------------
# WebSocket -> STM32
# -----------------------------

async def websocket_receiver(ws):

    while True:

        try:

            msg = await ws.recv()

            print("\nWS RX:")
            print(msg)

            data = json.loads(msg)

            # Ignore non-state packets
            if data.get("type") != "state":
                continue

            direction = data["bot"]["dir"]

            current_cell = get_current_cell(data)

            if current_cell is None:
                print("Current cell not found")
                continue

            Sx, Sy = data["start"]
            Gx, Gy = data["goal"]
            x, y, Snorth, Seast, Ssouth, Swest = current_cell
            north, south, west, east = [Seast,Swest, Snorth, Ssouth]
            # as per our algo the north is in right and south is in left but walls have diff order here (Maze coord -> Simulation coord)
            # (MNorth -> SEast, MSouth -> SWest , MEast -> SSouth , MWest -> SNorth )
            # MouseDirection = {"E":"N","W":"S","S":"E","N":"W"}
            
            MouseDirection = {
                "E": 0,  # NORTH
                "W": 1,  # SOUTH
                "N": 2,  # WEST
                "S": 3   # EAST
            }

            uart_packet = (
                # start(x,y), Goal(x,y), MouseDirection, currentposition(x,y), walls(N,S,W,E)
                f"{Sx:01x}{Sy:01x}{Gx:01x}{Gy:01x}{MouseDirection[direction]:01x}{x:01x}{y:01x}{north:01x}{south:01x}{west:01x}{east:01x}\n" 
            )

            print(f"UART TX -> {uart_packet.strip()}")

            ser.write(uart_packet.encode())

        except Exception as e:

            print("WebSocket RX Error:", e)

            await asyncio.sleep(1)


# -----------------------------
# STM32 -> WebSocket
# -----------------------------

async def uart_receiver(ws):

    while True:

        try:

            line = ser.readline()

            if line:

                move = (
                    line.decode(errors="ignore")
                    .strip()
                ).split()

                print(f"\nSTM32 RX -> {move}")

                action = None

                if move[0] == "[TMSG]":
                    move = move[1][0]

                if move == "F":
                    action = "forward"

                elif move == "L":
                    action = "left"

                elif move == "R":
                    action = "right"

                elif move == "U":
                    action = "uturn"
                elif move == "G":
                    print("Goal reached")


                if action:

                    payload = {
                        "cmd": "move",
                        "action": action
                    }

                    print(f"WS TX -> {payload}")

                    await ws.send(
                        json.dumps(payload)
                    )

        except Exception as e:

            print("UART RX Error:", e)

        await asyncio.sleep(0.01)


# -----------------------------
# Manual UART Console
# -----------------------------

async def console_sender():

    loop = asyncio.get_running_loop()

    while True:

        try:

            cmd = await loop.run_in_executor(
                None,
                input,
                "\nUART> "
            )

            if cmd.strip():

                ser.write(
                    (cmd + "\n").encode()
                )

                print(
                    f"UART TX -> {cmd}"
                )

        except Exception as e:

            print("Console Error:", e)


# -----------------------------
# Main Client
# -----------------------------

async def run_client(uri):

    async with websockets.connect(uri) as ws:

        print(f"Connected to {uri}")

        await asyncio.gather(
            websocket_receiver(ws),
            uart_receiver(ws),
            console_sender()
        )


# -----------------------------
# Entry Point
# -----------------------------

if __name__ == "__main__":

    try:

        asyncio.run(
            run_client(WS_SERVER)
        )

    except KeyboardInterrupt:

        print("\nBridge stopped.")