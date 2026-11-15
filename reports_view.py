import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m
import reports_logic as r

def report_main_view(frame):
    driver.clear_frame(frame)

    report_frame = tk.Frame(frame, background="#f7eed5")
    text = tk.Label(frame, text="Generate Reports", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    movie = tk.Button(frame, text="Movie", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_report_view(report_frame, view))
    awards = tk.Button(frame, text="Awards", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')
    actor = tk.Button(frame, text="Actor Filmography", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')
    back = tk.Button(frame, text="Back", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: m.main_menu(frame=frame))
    clear = tk.Button(frame, text="Clear View", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: clear_report_frame(report_frame))
    view = tk.Button(frame, text="View Report", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')

    text.place(relx=0.5, rely=0.07, anchor="center")
    movie.place(relx=0.2, rely=0.17, anchor="center", relwidth=0.17, height=50)
    awards.place(relx=0.5, rely=0.17, anchor="center", relwidth=0.17, height=50)
    actor.place(relx=0.8, rely=0.17, anchor="center", relwidth=0.17, height=50)
    back.place(relx=0.2, rely=0.92, anchor="center", relwidth=0.17, height=50)
    clear.place(relx=0.5, rely=0.92, anchor="center", relwidth=0.17, height=50)
    view.place(relx=0.8, rely=0.92, anchor="center", relwidth=0.17, height=50)

    report_frame.place(relx=0, rely=0.22, relwidth=1, relheight=0.65)

def clear_report_frame(report_frame):
    driver.clear_frame(report_frame)


""" FUNCTIONS RELATED TO GENERATING MOVIE REPORT """
# Movie Report GUI
def movie_report_view(report_frame, view_button):
    clear_report_frame(report_frame)

    start_text = tk.Label(report_frame, text="Start Year", background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    start_entry = tk.Entry(report_frame, font=("Futura", 20, 'bold'))
    end_text = tk.Label(report_frame, text="End Year", background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    end_entry = tk.Entry(report_frame, font=("Futura", 20, 'bold'))

    start_text.place(relx=0.07, rely=0.05)
    start_entry.place(relx=0.07, rely=0.13, relwidth=0.27, height=30)
    end_text.place(relx=0.07, rely=0.25)
    end_entry.place(relx=0.07, rely=0.33, relwidth=0.27, height=30)

    num_movs = tk.Label(report_frame, text="Movies Retrieved:", background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    num_movs.place(relx=0.07, rely=0.5)

    table_frame = tk.Frame(report_frame, background="black")
    table_frame.place(relx=0.38, rely=0, relwidth=0.55, relheight=1)
    table = ttk.Treeview(table_frame, columns=('title', 'date', 'genre', 'total', 'main'), show='headings')
    table.heading('title', text="Movie Title")
    table.heading('date', text="Release Date")
    table.heading('genre', text="Genre")
    table.heading('total', text="Total Cast Members")
    table.heading('main', text="Main Cast")
    table.place(relx=0, rely=0, relwidth=1, relheight=1)

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=table.xview)   # Horizontal scrollbar for Table
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)     # Vertical scrollbar for Table
    y_scroll.pack(side="right", fill="y")

    view_button.configure(command=lambda: movie_report_connect(start_entry.get(), end_entry.get(), table, num_movs))

# Connector Function for GUI and Movie Report Logic
def movie_report_connect(start, end, table, num_movs):
    records = r.get_movie_report(start, end)

    if type(records) == list and not records:   # Case for when no record is retrieved
        table.delete(*table.get_children())
        table.insert(parent='', index=0, values=("None retrieved", "None retrieved", "None retrieved", "None retrieved", "None retrieved"))
        return
    elif not records:
        return

    # Clears any previous data in the table
    table.delete(*table.get_children())

    num_records = len(records)

    main_casts = [("Unknown" if x[4] == None else x[4]) for x in records]   # Stores the string values of each row retrieved from main casts column in the query
    max_casts = max(s.count("\n") for s in main_casts)                      # Used for formatting the height of each row in the displayed table
    
    table_style = ttk.Style()
    table_style.configure("Treeview", rowheight=20*(max_casts+1))

    num_movs.config(text=f"Movies Retrieved: {num_records}")

    for i in range(num_records):
        idx = table.insert('', tk.END)

        table.set(idx, 'title', records[i][0])
        table.set(idx, 'date', records[i][1])
        table.set(idx, 'genre', records[i][2])
        table.set(idx, 'total', records[i][3])
        table.set(idx, 'main', main_casts[i])


""" FUNCTIONS RELATED TO GENERATING AWARDS REPORT """
def awards_report_view(report_frame, view_button):
    ...


""" FUNCTIONS RELATED TO GENERATING ACTOR FILMOGRAPHY REPORT """
def filmography_report_view(report_frame, view_button):
    ...