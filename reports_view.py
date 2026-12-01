import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import font as tkfont
import driver as driver
import main_menu as m
import reports_logic as r

def report_main_view(frame):
    driver.clear_frame(frame)

    report_frame = tk.Frame(frame, background="#f7eed5")
    text = tk.Label(frame, text="Generate Reports", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    movie = tk.Button(frame, text="Movie", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_report_view(report_frame, view))
    awards = tk.Button(frame, text="Awards", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: awards_report_view(report_frame, view))
    actor = tk.Button(frame, text="Actor Filmography", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: filmography_report_view(report_frame, view))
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

def fit_column(table, column, texts, minimum):
    table_font = tkfont.nametofont("TkDefaultFont") 
    widest = max([table_font.measure(str(text)) for text in texts] + [0])  
    table.column(column, width=max(minimum, widest + 30), stretch=False)  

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
    table.column('title', width=170, stretch=False)  
    table.column('date', width=100, stretch=False)  
    table.column('genre', width=90, stretch=False) 
    table.column('total', width=140, stretch=False)  
    table.column('main', width=300, stretch=False) 
    table.place(relx=0, rely=0, relwidth=1, relheight=1, width=-18, height=-18) 

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=table.xview) 
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)    
    y_scroll.pack(side="right", fill="y")
    table.configure(xscrollcommand=x_scroll.set, yscrollcommand=y_scroll.set)         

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

    main_casts = [("Unknown" if x[4] == None else x[4]) for x in records]   
    max_casts = max(s.count("\n") for s in main_casts)                      
    fit_column(table, 'main', [line for s in main_casts for line in s.split("\n")], 300)  
    fit_column(table, 'title', [x[0] for x in records], 170) 
    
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

    clear_report_frame(
        report_frame
    )

    organizations = (
        r.get_award_organizations()
    )

    years = (
        r.get_award_years()
    )

    org_text = tk.Label(
        report_frame,
        text="Organization",
        background="#f7eed5",
        font=("Futura",25,'bold'),
        foreground="#c7b332"
    )

    org_drop = ttk.Combobox(
        report_frame,
        values=organizations,
        state='readonly'
    )

    year_text = tk.Label(
        report_frame,
        text="Year",
        background="#f7eed5",
        font=("Futura",25,'bold'),
        foreground="#c7b332"
    )

    year_drop = ttk.Combobox(
        report_frame,
        values=years,
        state='readonly'
    )

    org_text.place(
        relx=0.05,
        rely=0.05
    )

    org_drop.place(
        relx=0.05,
        rely=0.13,
        relwidth=0.25
    )

    year_text.place(
        relx=0.05,
        rely=0.25
    )

    year_drop.place(
        relx=0.05,
        rely=0.33,
        relwidth=0.25
    )

    total_lbl = tk.Label(
        report_frame,
        text="Total Awards: 0",
        background="#f7eed5",
        font=("Futura",18,'bold'),
        foreground="#c7b332"
    )

    total_lbl.place(
        relx=0.05,
        rely=0.55
    )

    summary_box = tk.Listbox(
        report_frame
    )

    summary_box.place(
        relx=0.05,
        rely=0.65,
        relwidth=0.25,
        relheight=0.25
    )

    table_frame = tk.Frame(
        report_frame,
        background="black"
    )

    table_frame.place(
        relx=0.38,
        rely=0,
        relwidth=0.55,
        relheight=1
    )

    table = ttk.Treeview(
        table_frame,
        columns=(
            'category',
            'type',
            'recipient'
        ),
        show='headings'
    )

    table.heading(
        'category',
        text="Award Category"
    )

    table.heading(
        'type',
        text="Award Type"
    )

    table.heading(
        'recipient',
        text="Recipient"
    )

    table.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )
    
    x_scroll = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=table.xview
    )

    x_scroll.pack(
        side="bottom",
        fill="x"
    )

    y_scroll = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    y_scroll.pack(
        side="right",
        fill="y"
    )

    table.configure(
        xscrollcommand=x_scroll.set,
        yscrollcommand=y_scroll.set
    )

    view_button.configure(
        command=lambda:
        awards_report_connect(
            org_drop.get(),
            year_drop.get(),
            table,
            summary_box,
            total_lbl
        )
    )

def awards_report_connect(
        organization,
        year,
        table,
        summary_box,
        total_lbl):

    if organization == "":
        messagebox.showerror(
            "Missing Organization",
            "Please select an organization."
        )
        return

    if year == "":
        messagebox.showerror(
            "Missing Year",
            "Please select a year."
        )
        return

    result = r.get_award_report(
        organization,
        int(year)
    )

    if not result:
        return

    report, summary, total = result

    table.delete(*table.get_children())

    summary_box.delete(
        0,
        tk.END
    )

    if len(report) == 0:

        total_lbl.config(
            text="Total Awards: 0"
        )

        messagebox.showinfo(
            "No Results",
            "No awards found for the selected organization and year."
        )

        return

    for row in report:

        table.insert(
            '',
            tk.END,
            values=row
        )

    total_lbl.config(
        text=f"Total Awards: {total}"
    )

    for category, count in summary:

        summary_box.insert(
            tk.END,
            f"{category}: {count}"
        )


""" FUNCTIONS RELATED TO GENERATING ACTOR FILMOGRAPHY REPORT """
def filmography_report_view(report_frame, view_button):
    clear_report_frame(report_frame)

    actor_records, actors = r.get_filmography_actors()

    actor_text = tk.Label(report_frame, text = "Actor/Actress",
    background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    actor_drop = ttk.Combobox(report_frame, values=actors, font=("Futura", 20, 'bold'), state='readonly')
    start_text = tk.Label(report_frame, text="Start Year", background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    start_entry = tk.Entry(report_frame, font=("Futura", 20, 'bold'))
    end_text = tk.Label(report_frame, text="End Year", background="#f7eed5", font=("Futura", 25, 'bold'), foreground="#c7b332")
    end_entry = tk.Entry(report_frame, font=("Futura", 20, 'bold'))

    actor_text.place(relx=0.07, rely=0.0)
    actor_drop.place(relx=0.07, rely=0.08, relwidth=0.27, height=30)
    start_text.place(relx=0.07, rely=0.17)
    start_entry.place(relx=0.07, rely=0.25, relwidth=0.27, height=30)
    end_text.place(relx=0.07, rely=0.34)
    end_entry.place(relx=0.07, rely=0.42, relwidth=0.27, height=30)

    total_movs = tk.Label(report_frame, text="Movies Retrieved:", background="#f7eed5", font=("Futura", 18, 'bold'), foreground="#c7b332")
    total_awards = tk.Label(report_frame, text="Movie Awards Won:", background="#f7eed5", font=("Futura", 18, 'bold'), foreground="#c7b332")
    personal_awards = tk.Label(report_frame, text="Personal Awards Won:", background="#f7eed5", font=("Futura", 18, 'bold'), foreground="#c7b332")
    total_movs.place(relx=0.07, rely=0.55)
    total_awards.place(relx=0.07, rely=0.65)
    personal_awards.place(relx=0.07, rely=0.75)

    table_frame = tk.Frame(report_frame, background="black")
    table_frame.place(relx=0.38, rely=0, relwidth=0.55, relheight=1)
    table = ttk.Treeview(table_frame, columns=('title', 'date', 'genre', 'character', 'role', 'awards'), show='headings')
    table.heading('title', text="Movie Title")
    table.heading('date', text="Release Date")
    table.heading('genre', text="Genre")
    table.heading('character', text="Character Name")
    table.heading('role', text="Role Type")
    table.heading('awards', text="Movie Awards")
    table.column('title', width=170, stretch=False)  
    table.column('date', width=100, stretch=False) 
    table.column('genre', width=90, stretch=False) 
    table.column('character', width=140, stretch=False) 
    table.column('role', width=90, stretch=False) 
    table.column('awards', width=100, stretch=False) 
    table.place(relx=0, rely=0, relwidth=1, relheight=1, width=-18, height=-18) 

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=table.xview)   
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)     
    y_scroll.pack(side="right", fill="y")
    table.configure(xscrollcommand=x_scroll.set, yscrollcommand=y_scroll.set)         

    view_button.configure(command=lambda: filmography_report_connect(actor_drop, actor_records, start_entry.get(), end_entry.get(), table, total_movs, total_awards, personal_awards))

def filmography_report_connect(actor_drop, actor_records, start, end, table, total_movs, total_awards, personal_awards):
    index = actor_drop.current()
    actorID = None if index == -1 else actor_records[index][0]  

    records = r.get_filmography_report(actorID, start, end)

    if records is False:    
        return

    table.delete(*table.get_children())

    table_style = ttk.Style()
    table_style.configure("Treeview", rowheight=25)

    if not records:    
        table.insert(parent='', index=0, values=("None retrieved", "None retrieved", "None retrieved", "None retrieved", "None retrieved", "None retrieved"))
        movie_awards = 0
    else:
        for record in records:
            table.insert('', tk.END, values=record)

        movie_awards = sum(record[5] for record in records)

    total_movs.config(text=f"Movies ({start.strip()}-{end.strip()}): {len(records)}")
    total_awards.config(text=f"Movie Awards Won: {movie_awards}")
    personal_awards.config(text=f"Personal Awards Won: {r.get_personal_awards(actorID)}")


