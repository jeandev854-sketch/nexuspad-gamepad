import asyncio
import json
import websockets
import vgamepad as vg

# Création de la manette Xbox 360 virtuelle
gamepad = vg.VX360Gamepad()

# Correspondance des boutons HTML -> boutons Xbox 360
BUTTON_MAP = {
    "CROSS": vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
    "CIRCLE": vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
    "SQUARE": vg.XUSB_BUTTON.XUSB_GAMEPAD_X,
    "TRIANGLE": vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,
    "L1": vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER,
    "R1": vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER,
    "SHARE": vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK,
    "OPTIONS": vg.XUSB_BUTTON.XUSB_GAMEPAD_START,
    "PS": vg.XUSB_BUTTON.XUSB_GAMEPAD_GUIDE,
    "DPAD_UP": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
    "DPAD_DOWN": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
    "DPAD_LEFT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT,
    "DPAD_RIGHT": vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
}

async def handle_client(websocket):
    print(f"Manette connectée : {websocket.remote_address}")
    try:
        async for message in websocket:
            data = json.loads(message)
            pressed = set(data.get("buttons", []))

            # 1. Boutons
            for key, btn in BUTTON_MAP.items():
                if key in pressed:
                    gamepad.press_button(button=btn)
                else:
                    gamepad.release_button(button=btn)

            # 2. Gâchettes (L2 / R2 -> 0.0 à 1.0)
            triggers = data.get("triggers", {})
            gamepad.left_trigger_float(value_float=float(triggers.get("L2", 0.0)))
            gamepad.right_trigger_float(value_float=float(triggers.get("R2", 0.0)))

            # 3. Joysticks analogiques (axe Y inversé pour Xbox)
            sticks = data.get("sticks", {})
            lx = float(sticks.get("LX", 0.0))
            ly = -float(sticks.get("LY", 0.0))
            rx = float(sticks.get("RX", 0.0))
            ry = -float(sticks.get("RY", 0.0))

            gamepad.left_joystick_float(x_value_float=lx, y_value_float=ly)
            gamepad.right_joystick_float(x_value_float=rx, y_value_float=ry)

            # Envoyer l'état à Windows
            gamepad.update()
    except websockets.exceptions.ConnectionClosed:
        print("Manette déconnectée.")
    finally:
        # Remettre la manette au neutre à la déconnexion
        gamepad.reset()
        gamepad.update()

async def main():
    print("Serveur WebSocket démarré sur ws://0.0.0.0:8765")
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        await asyncio.Future()  # tourne en continu

if __name__ == "__main__":
    asyncio.run(main())