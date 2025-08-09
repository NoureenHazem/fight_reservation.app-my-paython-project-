import tkinter as tk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Flight Reservation", font=("TkDefaultFont", 20)).pack(pady=20)
        tk.Button(self, text="Book Flight", width=30, height=2, command=lambda: controller.show_frame("BookingPage")).pack(pady=8)
        tk.Button(self, text="View Reservations", width=30, height=2, command=lambda: controller.show_frame("ReservationsPage")).pack(pady=8)
        tk.Button(self, text="Quit", width=30, height=1, command=controller.destroy).pack(pady=16)
