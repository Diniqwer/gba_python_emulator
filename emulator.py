from pathlib import Path

class GBAEmulator:
    """Base de un emulador GBA: gestión de ROM y estado de controles.

    Este módulo NO ejecuta instrucciones ARM/Thumb ni genera vídeo/audio.
    """
    VALID_KEYS = {
        "Up": "UP", "Down": "DOWN", "Left": "LEFT", "Right": "RIGHT",
        "z": "A", "Z": "A", "x": "B", "X": "B",
        "Return": "START", "BackSpace": "SELECT",
        "a": "L", "A": "L", "s": "R", "S": "R",
    }

    def __init__(self):
        self.rom = None
        self.rom_path = None
        self.keys = {name: False for name in
                     ("UP", "DOWN", "LEFT", "RIGHT", "A", "B", "START", "SELECT", "L", "R")}

    def load_rom(self, filename):
        path = Path(filename)
        if path.suffix.lower() != ".gba":
            raise ValueError("Selecciona un archivo con extensión .gba.")
        data = path.read_bytes()
        if len(data) < 0xC0:
            raise ValueError("El archivo es demasiado pequeño para ser una ROM GBA válida.")
        self.rom = data
        self.rom_path = path
        title = data[0xA0:0xAC].decode("ascii", errors="replace").strip("\x00 ")
        code = data[0xAC:0xB0].decode("ascii", errors="replace")
        return {"title": title or "Sin título", "game_code": code, "size": len(data)}

    def set_key(self, keysym, pressed):
        key = self.VALID_KEYS.get(keysym)
        if key:
            self.keys[key] = pressed

    def button_state(self):
        return self.keys.copy()
