import tkinter as tk
from tkinter import ttk
import random
import threading
import time

PACKET_COUNT = 8
LOSS_PROBABILITY = 0.3

class StopAndWaitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stop-and-Wait Protocol Simulation")
        self.root.geometry("950x500")
        self.root.configure(bg="white")

        # Canvas for animation
        self.canvas = tk.Canvas(root, width=650, height=350, bg="white", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)

        # Draw sender and receiver
        self.sender = self.canvas.create_rectangle(50, 150, 150, 250, fill="lightblue")
        self.canvas.create_text(100, 130, text="Sender", font=("Arial", 12, "bold"))
        self.receiver = self.canvas.create_rectangle(500, 150, 600, 250, fill="lightgreen")
        self.canvas.create_text(550, 130, text="Receiver", font=("Arial", 12, "bold"))

        # Log panel
        self.log_frame = tk.Frame(root, bg="white")
        self.log_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.log_label = tk.Label(self.log_frame, text="Event Log", bg="white", font=("Arial", 14, "bold"))
        self.log_label.pack()
        self.log_box = tk.Text(self.log_frame, width=40, height=20, state=tk.DISABLED, font=("Arial", 10))
        self.log_box.pack(pady=5)

        # Progress bar
        self.progress = ttk.Progressbar(self.log_frame, length=200, mode="determinate", maximum=PACKET_COUNT)
        self.progress.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(self.log_frame, bg="white")
        btn_frame.pack()
        tk.Button(btn_frame, text="Simplex", command=self.run_simplex, width=15).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Stop-and-Wait", command=self.run_stop_and_wait, width=15).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Stop-and-Wait ARQ", command=self.run_stop_and_wait_arq, width=15).grid(row=0, column=2, padx=5)

    def log_event(self, message, color="black"):
        self.log_box.config(state=tk.NORMAL)
        self.log_box.insert(tk.END, message + "\n", color)
        self.log_box.tag_config(color, foreground=color)
        self.log_box.see(tk.END)
        self.log_box.config(state=tk.DISABLED)
        self.root.update()

    def animate_packet(self, start_x, start_y, end_x, end_y, text, color):
        rect = self.canvas.create_rectangle(start_x, start_y, start_x+60, start_y+25, fill=color)
        label = self.canvas.create_text(start_x+30, start_y+12, text=text, font=("Arial", 9, "bold"))
        steps = 30
        dx = (end_x - start_x) / steps
        dy = (end_y - start_y) / steps
        for _ in range(steps):
            self.canvas.move(rect, dx, dy)
            self.canvas.move(label, dx, dy)
            self.root.update()
            time.sleep(0.02)
        self.canvas.delete(rect)
        self.canvas.delete(label)

    def clear_canvas(self):
        self.canvas.delete("packet")
        self.progress["value"] = 0
        self.log_box.config(state=tk.NORMAL)
        self.log_box.delete(1.0, tk.END)
        self.log_box.config(state=tk.DISABLED)

    def run_simplex(self):
        self.clear_canvas()
        threading.Thread(target=self._simplex).start()

    def run_stop_and_wait(self):
        self.clear_canvas()
        threading.Thread(target=self._stop_and_wait).start()

    def run_stop_and_wait_arq(self):
        self.clear_canvas()
        threading.Thread(target=self._stop_and_wait_arq).start()

    def _simplex(self):
        for i in range(PACKET_COUNT):
            self.log_event(f"Sending Packet {i}", "blue")
            self.animate_packet(150, 180, 500, 180, f"P{i}", "lightblue")
            self.log_event(f"Packet {i} received", "green")
            self.progress["value"] = i+1
        self.log_event("Simplex Transmission Complete!", "purple")

    def _stop_and_wait(self):
        for i in range(PACKET_COUNT):
            self.log_event(f"Sending Packet {i}", "blue")
            self.animate_packet(150, 180, 500, 180, f"P{i}", "lightblue")
            self.log_event(f"ACK {i} received", "green")
            self.animate_packet(500, 220, 150, 220, f"A{i}", "lightgreen")
            self.progress["value"] = i+1
        self.log_event("Stop-and-Wait Transmission Complete!", "purple")

    def _stop_and_wait_arq(self):
        i = 0
        while i < PACKET_COUNT:
            self.log_event(f"Sending Packet {i}", "blue")
            self.animate_packet(150, 180, 500, 180, f"P{i}", "lightblue")

            if random.random() < LOSS_PROBABILITY:
                self.log_event(f"Packet {i} lost! Retrying...", "red")
                time.sleep(0.5)
                continue

            self.log_event(f"ACK {i} received", "green")
            self.animate_packet(500, 220, 150, 220, f"A{i}", "lightgreen")
            i += 1
            self.progress["value"] = i
        self.log_event("Stop-and-Wait ARQ Transmission Complete!", "purple")


# Run app
root = tk.Tk()
app = StopAndWaitApp(root)
root.mainloop()
