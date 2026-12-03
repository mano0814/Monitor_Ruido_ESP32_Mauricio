import tkinter as tk


class ModuloTest:
    def __init__(self, parent, callback_enviar_comando):
        self.parent = parent
        self.callback_enviar_comando = callback_enviar_comando

        self.frame = tk.Frame(parent, bg="#1E1E1E")

        tk.Label(
            self.frame,
            text="Diagnóstico y Test de Hardware (ESP32)",
            font=("Arial", 16, "bold"),
            fg="#FFFFFF",
            bg="#1E1E1E"
        ).pack(pady=(25, 8))

        tk.Label(
            self.frame,
            text="Control directo de actuadores físicos mediante MQTT (estudio/monitor/leds)",
            font=("Arial", 10),
            fg="#AAAAAA",
            bg="#1E1E1E"
        ).pack(pady=(0, 20))

        self.frame_botones = tk.Frame(self.frame, bg="#1E1E1E")
        self.frame_botones.pack(pady=10)

        botones_config = [
            ("Probar LED Verde", "verde", "#00C853", "#FFFFFF", 0, 0),
            ("Probar LED Amarillo", "amarillo", "#FFD600", "#000000", 0, 1),
            ("Probar LED Rojo", "solo_rojo", "#FF1744", "#FFFFFF", 1, 0),
            ("Probar Buzzer", "solo_buzzer", "#2979FF", "#FFFFFF", 1, 1),
            ("Secuencia Completa", "test", "#7C4DFF", "#FFFFFF", 2, 0),
            ("Apagar Todo", "off", "#424242", "#FFFFFF", 2, 1),
        ]

        for texto, comando, bg_color, fg_color, fila, col in botones_config:
            btn = tk.Button(
                self.frame_botones,
                text=texto,
                font=("Arial", 11, "bold"),
                bg=bg_color,
                fg=fg_color,
                activebackground=bg_color,
                activeforeground=fg_color,
                width=22,
                height=2,
                relief="flat",
                cursor="hand2",
                command=lambda cmd=comando, lbl=texto: self.ejecutar_test(cmd, lbl)
            )
            btn.grid(row=fila, column=col, padx=15, pady=10)

        self.lbl_estado = tk.Label(
            self.frame,
            text="Estado: Esperando comando de prueba...",
            font=("Arial", 11, "bold"),
            fg="#00E676",
            bg="#252525",
            padx=20,
            pady=10
        )
        self.lbl_estado.pack(pady=25)

    def ejecutar_test(self, comando, etiqueta):
        self.callback_enviar_comando(comando)
        self.lbl_estado.config(text=f"Último comando enviado: {etiqueta} ('{comando}')")

    def mostrar(self):
        self.frame.pack(fill="both", expand=True)

    def ocultar(self):
        self.frame.pack_forget()