import tkinter as tk
from tkinter import messagebox
import database

class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Book a Flight", font=("TkDefaultFont", 16)).grid(row=0, column=0, columnspan=2, pady=12)
        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}
        for i, label in enumerate(labels):
            tk.Label(self, text=label).grid(row=i+1, column=0, sticky="e", padx=8, pady=6)
            entry = tk.Entry(self, width=40)
            entry.grid(row=i+1, column=1, padx=8, pady=6)
            self.entries[label] = entry
        tk.Button(self, text="Submit", width=20, command=self.submit).grid(row=len(labels)+1, column=0, columnspan=2, pady=12)
        tk.Button(self, text="Back", width=20, command=lambda: controller.show_frame("HomePage")).grid(row=len(labels)+2, column=0, columnspan=2)

    def submit(self):
        name = self.entries["Name"].get().strip()
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat = self.entries["Seat Number"].get().strip()
        if not name or not flight_number:
            messagebox.showwarning("Missing fields", "Please fill at least Name and Flight Number.")
            return
        database.add_reservation(name, flight_number, departure, destination, date, seat)
        messagebox.showinfo("Saved", "Reservation added successfully.")
        # clear entries
        for e in self.entries.values():
            e.delete(0, tk.END)
        # go to reservations page
        self.controller.show_frame("ReservationsPage")
