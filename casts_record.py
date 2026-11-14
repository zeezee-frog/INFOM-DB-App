import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m
import cast_logic as c

role_types = ["Leading", "Supporting", "Cameo"]

def casts_main_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Cast Records", backgrounds="#f7eed5", font=("Futura", 75, 'bold'), foreground = "#c7b332")
    add = tk.Button(frame, text="Add Record", font = ("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: casts_add_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: casts_update_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda:casts_delete_menu(frame=frame))
    view = tk.Button(frame, text="View Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda:casts_view_menu(frame=frame))
    back = tk.Button(frame, text="Back to Main Menu", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda:m.main_menu(frame=frame))

    text.place(relx = 0.5, rely = 0.13, anchor="center")
    add.place(relx=0.26, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    update.place(relx=0.74, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    delete.place(relx=0.26, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    view.place(relx=0.74, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    back.place(relx=0.5, rely=0.86, anchor="center", relwidth=0.93, relheight=0.2)

def casts_add_menu(frame):
    driver.clear_frame(frame)
    #knockoff
