import tkinter as tk
from tkinter import messagebox, scrolledtext


# --------------------------------------------------------------------
# Palette
# --------------------------------------------------------------------
BG_MAIN = "#0B1220"
BG_PANEL = "#111A2B"
BG_CARD = "#162033"
BG_ELEVATED = "#1B2942"
TEXT_MAIN = "#E5EEF8"
TEXT_MUTED = "#8AA0BD"
ACCENT = "#0EA5E9"
ACCENT_ALT = "#F59E0B"
SUCCESS = "#22C55E"
BORDER = "#2A3B57"

COLORS = {
    7: "#38BDF8",
    6: "#2DD4BF",
    5: "#FBBF24",
    4: "#FB923C",
    3: "#F87171",
    2: "#C084FC",
    1: "#818CF8",
}

HEADERS = {
    7: "HTTP",
    6: "TLS",
    5: "SID=01",
    4: "TCP",
    3: "IP",
    2: "ETH",
}

LAYER_DESCRIPTIONS = {
    7: "Application utilisateur",
    6: "Formatage et chiffrement",
    5: "Gestion de session",
    4: "Segmentation et ports",
    3: "Adressage logique",
    2: "Trame locale",
    1: "Transmission binaire",
}


def shorten(text, limit=68):
    """Coupe un texte trop long pour qu'il reste lisible dans l'interface."""
    return text if len(text) <= limit else text[: limit - 3] + "..."


class OSILayerCard(tk.Frame):
    """Carte de couche avec état, rôle et aperçu des données."""

    def __init__(self, parent, level, name, role_label):
        super().__init__(
            parent,
            bg=BG_CARD,
            highlightthickness=1,
            highlightbackground=BORDER,
            padx=10,
            pady=7,
        )
        self.color = COLORS[level]

        head = tk.Frame(self, bg=BG_CARD)
        head.pack(fill="x")

        self.badge = tk.Label(
            head,
            text=f"L{level}",
            bg=self.color,
            fg=BG_MAIN,
            font=("Segoe UI", 8, "bold"),
            padx=7,
            pady=2,
        )
        self.badge.pack(side="left")

        title_wrap = tk.Frame(head, bg=BG_CARD)
        title_wrap.pack(side="left", fill="x", expand=True, padx=(10, 0))

        tk.Label(
            title_wrap,
            text=name,
            bg=BG_CARD,
            fg=TEXT_MAIN,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        ).pack(fill="x")

        self.role = tk.Label(
            title_wrap,
            text=role_label,
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 7),
            anchor="w",
        )
        self.role.pack(fill="x")

        self.state_label = tk.Label(
            head,
            text="En attente",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=("Segoe UI", 7, "bold"),
            padx=6,
            pady=2,
        )
        self.state_label.pack(side="right")

        self.description = tk.Label(
            self,
            text=LAYER_DESCRIPTIONS[level],
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 7),
            anchor="w",
        )
        self.description.pack(fill="x", pady=(5, 1))

        self.data_label = tk.Label(
            self,
            text="Aucune donnée traitée.",
            bg=BG_CARD,
            fg=TEXT_MAIN,
            font=("Consolas", 8),
            justify="left",
            anchor="w",
            wraplength=280,
        )
        self.data_label.pack(fill="x")

    def set_state(self, status, detail, color=None):
        color = color or self.color
        self.config(highlightbackground=color, highlightthickness=2)
        self.state_label.config(text=status, fg=color)
        self.data_label.config(text=shorten(detail, 90), fg=TEXT_MAIN)

    def reset(self):
        self.config(highlightbackground=BORDER, highlightthickness=1)
        self.state_label.config(text="En attente", fg=TEXT_MUTED)
        self.data_label.config(text="Aucune donnée traitée.", fg=TEXT_MAIN)


class TransmissionCanvas(tk.Frame):
    """Canal central qui illustre le transit du paquet."""

    def __init__(self, parent):
        super().__init__(parent, bg=BG_PANEL, highlightthickness=1, highlightbackground=BORDER)
        tk.Label(
            self,
            text="Canal de transmission",
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=16, pady=(14, 4))

        tk.Label(
            self,
            text="Le paquet encapsulé traverse le support physique avant d'être décapsulé.",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
            wraplength=260,
            justify="left",
        ).pack(anchor="w", padx=16)

        self.canvas = tk.Canvas(
            self,
            width=280,
            height=170,
            bg=BG_PANEL,
            highlightthickness=0,
        )
        self.canvas.pack(fill="x", padx=8, pady=14)

        self.canvas.create_rectangle(20, 52, 82, 118, outline=ACCENT, width=2)
        self.canvas.create_rectangle(198, 52, 260, 118, outline=SUCCESS, width=2)
        self.canvas.create_text(51, 85, text="Client", fill=TEXT_MAIN, font=("Segoe UI", 10, "bold"))
        self.canvas.create_text(229, 85, text="Serveur", fill=TEXT_MAIN, font=("Segoe UI", 10, "bold"))
        self.canvas.create_line(82, 85, 198, 85, fill=BORDER, width=4, smooth=True)
        self.packet = self.canvas.create_oval(92, 72, 118, 98, fill=ACCENT_ALT, outline="")
        self.packet_label = self.canvas.create_text(
            105, 58, text="Paquet", fill=TEXT_MUTED, font=("Segoe UI", 8, "bold")
        )

    def reset(self):
        self.canvas.coords(self.packet, 92, 72, 118, 98)
        self.canvas.itemconfig(self.packet, fill=ACCENT_ALT)
        self.canvas.itemconfig(self.packet_label, text="Paquet", fill=TEXT_MUTED)

    def place_left(self):
        self.canvas.coords(self.packet, 92, 72, 118, 98)
        self.canvas.itemconfig(self.packet_label, text="Encapsulé", fill=ACCENT_ALT)

    def place_right(self):
        self.canvas.coords(self.packet, 162, 72, 188, 98)
        self.canvas.itemconfig(self.packet_label, text="Reçu", fill=SUCCESS)
        self.canvas.itemconfig(self.packet, fill=SUCCESS)

    def move_packet(self, progress):
        start_x = 92
        end_x = 162
        x1 = start_x + (end_x - start_x) * progress
        x2 = x1 + 26
        self.canvas.coords(self.packet, x1, 72, x2, 98)
        self.canvas.itemconfig(self.packet_label, text="Transit", fill=ACCENT_ALT)


class ScrollablePanel(tk.Frame):
    """Panneau scrollable pour garder visibles toutes les couches."""

    def __init__(self, parent, title, subtitle, color):
        super().__init__(parent, bg=BG_PANEL, highlightthickness=1, highlightbackground=BORDER)

        header = tk.Frame(self, bg=BG_PANEL, padx=12, pady=10)
        header.pack(fill="x")

        tk.Label(
            header,
            text=title,
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")
        tk.Label(
            header,
            text=subtitle,
            bg=BG_PANEL,
            fg=color,
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(1, 0))

        viewport = tk.Frame(self, bg=BG_PANEL)
        viewport.pack(fill="both", expand=True, padx=(8, 10), pady=(0, 8))

        # En Tkinter, une Frame seule ne défile pas :
        # on place donc la Frame dans un Canvas + Scrollbar.
        self.canvas = tk.Canvas(viewport, bg=BG_PANEL, highlightthickness=0, bd=0)
        self.scrollbar = tk.Scrollbar(viewport, orient="vertical", command=self.canvas.yview)
        self.body = tk.Frame(self.canvas, bg=BG_PANEL)

        self.window_id = self.canvas.create_window((0, 0), window=self.body, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.body.bind(
            "<Configure>",
            lambda event: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.bind("<Configure>", self._resize_body)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

    def _resize_body(self, event):
        self.canvas.itemconfigure(self.window_id, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


class OSISimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulation graphique du modele OSI")
        self.root.geometry("1240x760")
        self.root.minsize(960, 620)
        self.root.configure(bg=BG_MAIN)

        self.layers = [
            (7, "Application"),
            (6, "Presentation"),
            (5, "Session"),
            (4, "Transport"),
            (3, "Reseau"),
            (2, "Liaison"),
            (1, "Physique"),
        ]

        self.pending_after_ids = []
        self.running = False

        self._setup_ui()
        self.reset_simulation()

    def _setup_ui(self):
        # 1) En-tete
        header = tk.Frame(self.root, bg=BG_MAIN, padx=22, pady=16)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Simulation du transit des donnees dans le modele OSI",
            bg=BG_MAIN,
            fg=TEXT_MAIN,
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Visualisez l'encapsulation, le passage sur le support physique et la decapsulation, couche par couche.",
            bg=BG_MAIN,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(6, 0))

        # 2) Zone de controle
        controls = tk.Frame(
            self.root,
            bg=BG_PANEL,
            highlightthickness=1,
            highlightbackground=BORDER,
            padx=14,
            pady=12,
        )
        controls.pack(fill="x", padx=22)

        tk.Label(
            controls,
            text="Message a transmettre",
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            font=("Segoe UI", 10, "bold"),
        ).grid(row=0, column=0, sticky="w")

        self.entry = tk.Entry(
            controls,
            bg=BG_CARD,
            fg=TEXT_MAIN,
            insertbackground=TEXT_MAIN,
            relief="flat",
            font=("Segoe UI", 11),
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=ACCENT,
        )
        self.entry.grid(row=1, column=0, sticky="ew", padx=(0, 12), pady=(6, 0), ipady=5)
        self.entry.insert(0, "Bonjour, ceci est un message HTTP.")

        action_bar = tk.Frame(controls, bg=BG_PANEL)
        action_bar.grid(row=1, column=1, sticky="e", pady=(8, 0))

        self.run_button = tk.Button(
            action_bar,
            text="Lancer la simulation",
            command=self.run_simulation,
            bg=ACCENT,
            fg=BG_MAIN,
            activebackground="#38BDF8",
            activeforeground=BG_MAIN,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=6,
            cursor="hand2",
        )
        self.run_button.pack(side="left")

        self.reset_button = tk.Button(
            action_bar,
            text="Reinitialiser",
            command=self.reset_simulation,
            bg=BG_ELEVATED,
            fg=TEXT_MAIN,
            activebackground=BORDER,
            activeforeground=TEXT_MAIN,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=6,
            cursor="hand2",
        )
        self.reset_button.pack(side="left", padx=(10, 0))

        tk.Label(
            controls,
            text="Vitesse",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
        ).grid(row=0, column=1, sticky="e")

        self.speed_scale = tk.Scale(
            controls,
            from_=0.6,
            to=1.8,
            resolution=0.1,
            orient="horizontal",
            showvalue=True,
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            troughcolor=BG_CARD,
            highlightthickness=0,
            activebackground=ACCENT,
            length=140,
        )
        self.speed_scale.set(1.0)
        self.speed_scale.grid(row=0, column=2, rowspan=2, sticky="e", padx=(14, 0))
        controls.grid_columnconfigure(0, weight=1)

        # 3) Resume de l'etat courant
        info_panel = tk.Frame(self.root, bg=BG_MAIN, padx=22, pady=12)
        info_panel.pack(fill="x")

        self.packet_preview = self._build_info_card(info_panel, "Paquet courant", "Aucune donnee.")
        self.packet_preview.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.binary_preview = self._build_info_card(info_panel, "Support physique", "En attente de serialisation.")
        self.binary_preview.pack(side="left", fill="both", expand=True, padx=12)

        self.status_preview = self._build_info_card(info_panel, "Etat global", "Pret a simuler le transit.")
        self.status_preview.pack(side="left", fill="both", expand=True, padx=(12, 0))

        # 4) Les 2 piles OSI et le canal au centre
        main_zone = tk.Frame(self.root, bg=BG_MAIN, padx=22)
        main_zone.pack(fill="both", expand=True)

        self.sender_panel = ScrollablePanel(main_zone, "Emetteur", "Encapsulation", ACCENT)
        self.sender_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.channel_panel = TransmissionCanvas(main_zone)
        self.channel_panel.pack(side="left", fill="y", padx=10)

        self.receiver_panel = ScrollablePanel(main_zone, "Recepteur", "Decapsulation", SUCCESS)
        self.receiver_panel.pack(side="left", fill="both", expand=True, padx=(10, 0))

        self.sender_body = self.sender_panel.body
        self.receiver_body = self.receiver_panel.body

        self.sender_cards = self._build_layer_cards(
            self.sender_body, self.layers, "Ajout d'information de controle"
        )
        self.receiver_cards = self._build_layer_cards(
            self.receiver_body, reversed(self.layers), "Lecture et retrait des en-tetes"
        )

        # 5) Journal texte de la simulation
        log_frame = tk.Frame(
            self.root,
            bg=BG_PANEL,
            highlightthickness=1,
            highlightbackground=BORDER,
            padx=14,
            pady=10,
        )
        log_frame.pack(fill="x", padx=22, pady=14)

        tk.Label(
            log_frame,
            text="Journal de simulation",
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w")

        self.log_widget = scrolledtext.ScrolledText(
            log_frame,
            height=4,
            bg=BG_CARD,
            fg=TEXT_MAIN,
            insertbackground=TEXT_MAIN,
            relief="flat",
            wrap="word",
            font=("Consolas", 9),
            highlightthickness=1,
            highlightbackground=BORDER,
        )
        self.log_widget.pack(fill="both", expand=True, pady=(10, 0))
        self.log_widget.config(state="disabled")

    def _build_layer_cards(self, parent, layers, role_label):
        cards = {}
        for level, name in layers:
            cards[level] = OSILayerCard(parent, level, name, role_label)
            cards[level].pack(fill="x", pady=5)
        return cards

    def _build_info_card(self, parent, title, initial_text):
        card = tk.Frame(parent, bg=BG_PANEL, highlightthickness=1, highlightbackground=BORDER, padx=14, pady=12)
        tk.Label(card, text=title, bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 9, "bold")).pack(anchor="w")
        label = tk.Label(
            card,
            text=initial_text,
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            font=("Consolas", 10),
            justify="left",
            anchor="w",
            wraplength=360,
        )
        label.pack(anchor="w", fill="x", pady=(8, 0))
        card.content = label
        return card

    def reset_simulation(self):
        # On annule toutes les animations deja programmees avec `after`.
        for after_id in self.pending_after_ids:
            try:
                self.root.after_cancel(after_id)
            except tk.TclError:
                pass
        self.pending_after_ids.clear()
        self.running = False
        self.run_button.config(state="normal")

        self._set_preview(self.packet_preview, "Aucune donnee.")
        self._set_preview(self.binary_preview, "En attente de serialisation.")
        self._set_preview(self.status_preview, "Pret a simuler le transit.")
        self.channel_panel.reset()

        for card in list(self.sender_cards.values()) + list(self.receiver_cards.values()):
            card.reset()

        self._set_log("")

    def run_simulation(self):
        message = self.entry.get().strip()
        if not message:
            messagebox.showwarning("Message vide", "Entrez un message avant de lancer la simulation.")
            return
        if self.running:
            return

        self.reset_simulation()
        self.running = True
        self.run_button.config(state="disabled")

        self._set_status("Simulation en cours : encapsulation du message.")
        self._append_log(f"Message initial : {message}")

        # `current_data` represente le paquet tel qu'il evolue a chaque couche.
        current_data = message
        delay = 0

        # Encapsulation : chaque couche ajoute son en-tete.
        for level in range(7, 1, -1):
            header = HEADERS[level]
            before_data = current_data
            current_data = f"[{header}] {current_data}"
            self._schedule(delay, self._handle_send_step, level, before_data, current_data)
            delay += self._duration(850)

        binary = self._to_binary(current_data)
        self._schedule(delay, self._handle_physical_send, current_data, binary)
        delay += self._duration(850)

        self._schedule(delay, self._set_status, "Le paquet traverse maintenant le canal physique.")
        self._schedule(delay, self.channel_panel.place_left)
        self._schedule(delay, self._append_log, "Le paquet encapsule est envoye sur le canal.")
        self._schedule_transit(delay)
        delay += self._duration(1200)

        recv_data = current_data
        self._schedule(delay, self._handle_receive_physical, binary)
        delay += self._duration(850)

        # Decapsulation : le recepteur retire les en-tetes dans l'ordre inverse.
        for level in range(2, 8):
            after_data = self._strip_header(level, recv_data)
            self._schedule(delay, self._handle_receive_step, level, recv_data, after_data)
            recv_data = after_data
            delay += self._duration(850)

        self._schedule(delay, self._finish_simulation, recv_data)

    def _schedule(self, delay, callback, *args):
        # `after` execute une fonction plus tard sans bloquer la fenetre.
        after_id = self.root.after(delay, callback, *args)
        self.pending_after_ids.append(after_id)

    def _duration(self, base):
        return int(base / max(self.speed_scale.get(), 0.1))

    def _to_binary(self, text):
        return " ".join(format(ord(char), "08b") for char in text)

    def _strip_header(self, level, data):
        prefix = f"[{HEADERS[level]}] "
        return data[len(prefix):] if data.startswith(prefix) else data

    def _handle_send_step(self, level, before_data, after_data):
        card = self.sender_cards[level]
        action = f"Ajout de l'en-tete {HEADERS[level]}"
        card.set_state("Encapsulation", f"{action} -> {after_data}")
        self._set_preview(self.packet_preview, after_data, 140)
        self._set_status(f"Couche {level} : {action}.")
        self._append_log(f"Emetteur L{level} : {action}. Avant = {before_data} | Apres = {after_data}")

    def _handle_physical_send(self, packet, binary):
        self.sender_cards[1].set_state("Serialization", "Conversion du paquet en suite de bits", COLORS[1])
        self._set_preview(self.packet_preview, packet, 140)
        self._set_preview(self.binary_preview, binary, 140)
        self._set_status("Couche 1 : le paquet est converti en bits.")
        self._append_log("Emetteur L1 : serialisation du paquet en bitstream.")

    def _schedule_transit(self, start_delay):
        # Une animation = plusieurs petits deplacements successifs.
        steps = 18
        total_duration = self._duration(1200)
        step_time = max(total_duration // steps, 1)
        for index in range(steps + 1):
            progress = index / steps
            self._schedule(start_delay + index * step_time, self.channel_panel.move_packet, progress)
        self._schedule(start_delay + total_duration, self.channel_panel.place_right)

    def _handle_receive_physical(self, binary):
        self.receiver_cards[1].set_state("Reception", "Lecture du flux binaire recu", COLORS[1])
        self._set_preview(self.binary_preview, binary, 140)
        self._set_status("Le recepteur reconstruit le flux binaire.")
        self._append_log("Recepteur L1 : reception des bits depuis le support physique.")

    def _handle_receive_step(self, level, before_data, after_data):
        card = self.receiver_cards[level]
        if level < 7:
            action = f"Retrait de l'en-tete {HEADERS[level]}"
            state = "Decapsulation"
        else:
            action = "Remise du message a l'application"
            state = "Message final"

        card.set_state(state, f"{action} -> {after_data}")
        self._set_preview(self.packet_preview, after_data, 140)
        self._set_status(f"Couche {level} cote recepteur : {action}.")
        self._append_log(f"Recepteur L{level} : {action}. Avant = {before_data} | Apres = {after_data}")

    def _finish_simulation(self, final_message):
        self.running = False
        self.run_button.config(state="normal")
        self._set_status("Simulation terminee : le message a ete livre a l'application cible.")
        self._append_log(f"Simulation terminee. Message recu : {final_message}")
        messagebox.showinfo("Transmission reussie", f"Message final recu :\n\n{final_message}")

    def _set_status(self, text):
        self._set_preview(self.status_preview, text)

    def _set_preview(self, card, text, limit=None):
        if limit:
            text = shorten(text, limit)
        card.content.config(text=text)

    def _append_log(self, line):
        self.log_widget.config(state="normal")
        self.log_widget.insert("end", line + "\n")
        self.log_widget.see("end")
        self.log_widget.config(state="disabled")

    def _set_log(self, text):
        self.log_widget.config(state="normal")
        self.log_widget.delete("1.0", "end")
        if text:
            self.log_widget.insert("1.0", text)
        self.log_widget.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = OSISimulator(root)
    root.mainloop()
