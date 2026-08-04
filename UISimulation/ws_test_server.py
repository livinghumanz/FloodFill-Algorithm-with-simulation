#!/usr/bin/env python3
"""
Simple WebSocket test server for the RaspRover Maze UI demo.

Sits on 0.0.0.0:8765 by default and echoes messages to all connected clients.
Also provides a small command-line prompt to broadcast test JSON strings to clients.

Usage:
    python UISimulation/ws_test_server.py

Requirements:
    pip install websockets
"""
import asyncio
import json
import websockets

CLIENTS = set()

async def handler(ws):
    CLIENTS.add(ws)
    addr = ws.remote_address
    print(f"Client connected: {addr}")
    try:
        async for msg in ws:
            print("RX:", msg)
            # Echo to all clients (including sender)
            await broadcast(msg)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        CLIENTS.remove(ws)
        print(f"Client disconnected: {addr}")

async def broadcast(message: str):
    dead = []
    for c in list(CLIENTS):
        try:
            await c.send(message)
        except Exception:
            dead.append(c)
    for d in dead:
        if d in CLIENTS:
            CLIENTS.remove(d)

async def stdin_sender():
    """Read lines from stdin and send them to connected clients (JSON-friendly)."""
    loop = asyncio.get_running_loop()
    while True:
        line = await loop.run_in_executor(None, input, "server> ")
        line = line.strip()
        if not line:
            continue
        # try to validate JSON, if not just send raw
        try:
            json.loads(line)
        except Exception:
            # wrap as message
            line = json.dumps({"server_msg": line})
        await broadcast(line)

async def main():
    print("Starting WS server on 0.0.0.0:8765")
    server = await websockets.serve(handler, "0.0.0.0", 8765)
    print("Type JSON lines to broadcast to connected clients (server> )")
    await stdin_sender()
    await server.wait_closed()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Server stopped")
