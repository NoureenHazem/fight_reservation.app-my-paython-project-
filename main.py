import tkinter as tk
from database import init_db
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation")
        self.geometry("900x550")
        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        self.frames = {}
        for F in (HomePage, BookingPage, ReservationsPage, EditReservationPage):
            frame = F(container, self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame("HomePage")

    def show_frame(self, name, **kwargs):
        frame = self.frames[name]
        # call refresh if exists (useful to reload data)
        if hasattr(frame, "refresh"):
            frame.refresh(**kwargs)
        frame.tkraise()

if __name__ == "__main__":
    init_db()
    app = App()
    app.mainloop()
