import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from emulator import GBAEmulator

class GBAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python GBA Emulator")
        self.root.geometry("720x520")
        self.root.configure(bg="#20242b")
        self.emulator = GBAEmulator()
        self.rom_path = None

        top = tk.Frame(root, bg="#20242b")
        top.pack(fill="x", padx=12, pady=12)
        tk.Button(top, text="Abrir ROM (.gba)", command=self.open_rom,
                  bg="#3d8b63", fg="white", relief="flat", padx=12, pady=7).pack(side="left")
        self.status = tk.Label(top, text="Sin ROM cargada", fg="#d9e1ea", bg="#20242b")
        self.status.pack(side="left", padx=12)

        self.screen = tk.Canvas(root, width=480, height=320, bg="#101010",
                                highlightthickness=2, highlightbackground="#657080")
        self.screen.pack(pady=12)
        self.screen.create_text(240, 160, text="GAME BOY ADVANCE\nAbre una ROM .gba",
                               fill="#8ca0b3", font=("Consolas", 18), justify="center")

        controls = tk.LabelFrame(root, text="Controles", fg="white", bg="#20242b",
                                 padx=10, pady=8)
        controls.pack(fill="x", padx=12, pady=8)
        tk.Label(controls, text="Flechas: movimiento    Z: A    X: B    Enter: Start    Backspace: Select",
                 fg="#d9e1ea", bg="#20242b").pack()
        tk.Label(root, text="Nota: esta versión carga ROMs y proporciona la interfaz/controles base. "
                 "No implementa todavía la CPU, gráficos ni audio de GBA.",
                 fg="#f0c674", bg="#20242b", wraplength=680, justify="center").pack(padx=16, pady=8)

        self.root.bind("<KeyPress>", self.key_down)
        self.root.bind("<KeyRelease>", self.key_up)

    def open_rom(self):
        path = filedialog.askopenfilename(filetypes=[("Game Boy Advance ROM", "*.gba"), ("Todos los archivos", "*.*")])
        if not path:
            return
        try:
            info = self.emulator.load_rom(path)
        except (OSError, ValueError) as exc:
            messagebox.showerror("No se pudo cargar la ROM", str(exc))
            return
        self.rom_path = path
        self.status.config(text=f"{Path(path).name} — {info['size']:,} bytes")
        self.screen.delete("all")
        self.screen.create_text(240, 140, text="ROM cargada correctamente",
                                fill="#8bd5a1", font=("Consolas", 18))
        self.screen.create_text(240, 180, text="El núcleo de emulación aún no está implementado",
                                fill="#d9e1ea", font=("Consolas", 11))

    def key_down(self, event):
        self.emulator.set_key(event.keysym, True)

    def key_up(self, event):
        self.emulator.set_key(event.keysym, False)

if __name__ == "__main__":
    root = tk.Tk()
    GBAApp(root)
    root.mainloop()
