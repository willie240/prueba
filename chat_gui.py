import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox

HOST = "127.0.0.1"
PORT = 5000


class ChatGUI:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Chat en Python")
        self.root.geometry("700x500")
        self.root.minsize(500, 400)

        self.client: socket.socket | None = None
        self.nickname = ""
        self.connected = False

        self.build_login_view()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.mainloop()

    def build_login_view(self) -> None:
        self.clear_window()

        frame = ttk.Frame(self.root, padding=24)
        frame.pack(expand=True)

        ttk.Label(frame, text="Chat en Python", font=("Segoe UI", 18, "bold")).pack(pady=(0, 20))
        ttk.Label(frame, text="Ingresa tu nombre para entrar al chat").pack(pady=(0, 10))

        self.name_var = tk.StringVar()
        entry = ttk.Entry(frame, textvariable=self.name_var, width=30)
        entry.pack(pady=10)
        entry.focus()

        ttk.Button(frame, text="Entrar al chat", command=self.connect_to_server).pack(pady=10)

    def build_chat_view(self) -> None:
        self.clear_window()

        top = ttk.Frame(self.root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text=f"Conectado como {self.nickname}", font=("Segoe UI", 11, "bold")).pack(anchor="w")

        self.messages_box = tk.Text(self.root, wrap="word", state="disabled", padx=10, pady=10)
        self.messages_box.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        bottom = ttk.Frame(self.root, padding=(10, 0, 10, 10))
        bottom.pack(fill="x")

        self.message_var = tk.StringVar()
        entry = ttk.Entry(bottom, textvariable=self.message_var)
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda event: self.send_message())
        entry.focus()

        ttk.Button(bottom, text="Enviar", command=self.send_message).pack(side="left", padx=(10, 0))

        self.root.bind("<Escape>", lambda event: self.on_close())

    def clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()

    def connect_to_server(self) -> None:
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("Nombre requerido", "Escribe un nombre para entrar al chat.")
            return

        self.nickname = name
        try:
            self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client.connect((HOST, PORT))
            self.client.send(name.encode("utf-8"))
        except OSError as exc:
            messagebox.showerror("Error de conexión", f"No se pudo conectar al servidor: {exc}")
            return

        self.connected = True
        self.build_chat_view()
        threading.Thread(target=self.receive_messages, daemon=True).start()
        self.append_message("Conectado al servidor. ¡Empieza a chatear!\n")

    def send_message(self) -> None:
        if not self.connected or self.client is None:
            return

        message = self.message_var.get().strip()
        if not message:
            return

        if message.lower() == "/salir":
            self.client.send(message.encode("utf-8"))
            self.on_close()
            return

        self.client.send(message.encode("utf-8"))
        self.append_message(f"Tú: {message}\n")
        self.message_var.set("")

    def receive_messages(self) -> None:
        while self.connected:
            try:
                incoming = self.client.recv(2048).decode("utf-8")
            except OSError:
                break

            if not incoming:
                break

            self.root.after(0, self.append_message, incoming)

        self.root.after(0, self.handle_disconnect)

    def append_message(self, message: str) -> None:
        if not hasattr(self, "messages_box"):
            return
        self.messages_box.configure(state="normal")
        self.messages_box.insert("end", message)
        self.messages_box.see("end")
        self.messages_box.configure(state="disabled")

    def handle_disconnect(self) -> None:
        if self.connected:
            self.connected = False
            self.append_message("Se perdió la conexión con el servidor.\n")

    def on_close(self) -> None:
        if self.client is not None:
            try:
                self.client.send(b"/salir")
            except OSError:
                pass
            self.client.close()
            self.client = None
        self.connected = False
        self.root.destroy()


if __name__ == "__main__":
    ChatGUI()
