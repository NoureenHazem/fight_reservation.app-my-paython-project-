import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Reservations", font=("TkDefaultFont", 16)).pack(pady=10)
        cols = ("id","name","flight_number","departure","destination","date","seat_number")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c.replace('_',' ').capitalize())
            self.tree.column(c, width=110, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=12, pady=8)
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="Edit", width=12, command=self.edit).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Delete", width=12, command=self.delete).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Back", width=12, command=lambda: controller.show_frame("HomePage")).pack(side="left", padx=6)

    def refresh(self, **kwargs):
        # clear
        for i in self.tree.get_children():
            self.tree.delete(i)
        # fetch
        for row in database.get_reservations():
            self.tree.insert("", "end", values=(row["id"], row["name"], row["flight_number"], row["departure"], row["destination"], row["date"], row["seat_number"]))

    def selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation from the list.")
            return None
        item = self.tree.item(sel[0])
        return item["values"][0]

    def edit(self):
        rid = self.selected_id()
        if rid:
            self.controller.show_frame("EditReservationPage", res_id=rid)

    def delete(self):
        rid = self.selected_id()
        if rid and messagebox.askyesno("Confirm", "Are you sure you want to delete this reservation?"):
            database.delete_reservation(rid)
            self.refresh()
