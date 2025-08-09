import tkinter as tk
from tkinter import messagebox
import database

class EditReservationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Edit Reservation", font=("TkDefaultFont", 16)).grid(row=0,column=0,columnspan=2,pady=10)
        labels = ["Name","Flight Number","Departure","Destination","Date (YYYY-MM-DD)","Seat Number"]
        self.entries = {}
        for i, label in enumerate(labels):
            tk.Label(self, text=label).grid(row=i+1, column=0, sticky="e", padx=8, pady=6)
            entry = tk.Entry(self, width=40)
            entry.grid(row=i+1, column=1, padx=8, pady=6)
            self.entries[label]=entry
        tk.Button(self, text="Update", width=18, command=self.update).grid(row=len(labels)+1, column=0, columnspan=2, pady=8)
        tk.Button(self, text="Back", width=18, command=lambda: controller.show_frame("ReservationsPage")).grid(row=len(labels)+2, column=0, columnspan=2)
        self.current_id = None

    def refresh(self, res_id=None):
        if res_id is None:
            return
        row = database.get_reservation(res_id)
        if not row:
            messagebox.showerror("Error", "Reservation not found.")
            self.controller.show_frame("ReservationsPage")
            return
        self.current_id = res_id
        # fill entries
        self.entries["Name"].delete(0, tk.END); self.entries["Name"].insert(0, row["name"])
        self.entries["Flight Number"].delete(0, tk.END); self.entries["Flight Number"].insert(0, row["flight_number"])
        self.entries["Departure"].delete(0, tk.END); self.entries["Departure"].insert(0, row["departure"])
        self.entries["Destination"].delete(0, tk.END); self.entries["Destination"].insert(0, row["destination"])
        self.entries["Date (YYYY-MM-DD)"].delete(0, tk.END); self.entries["Date (YYYY-MM-DD)"].insert(0, row["date"])
        self.entries["Seat Number"].delete(0, tk.END); self.entries["Seat Number"].insert(0, row["seat_number"])

    def update(self):
        if self.current_id is None:
            messagebox.showwarning("No reservation", "No reservation loaded for update.")
            return
        name = self.entries["Name"].get().strip()
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat = self.entries["Seat Number"].get().strip()
        if not name or not flight_number:
            messagebox.showwarning("Missing", "Please provide at least Name and Flight Number.")
            return
        database.update_reservation(self.current_id, name, flight_number, departure, destination, date, seat)
        messagebox.showinfo("Updated", "Reservation updated successfully.")
        self.controller.show_frame("ReservationsPage")
