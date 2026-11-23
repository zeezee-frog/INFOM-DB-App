import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m
import cast_logic as c

role_types = ["Leading", "Supporting", "Cameo"]

def show_attributes(listbox, castID):
    listbox.delete(0, tk.END)
    cID, movie, actor, role, roleType = c.get_attributes(castID)

    listbox.insert(tk.END, f"ID: {cID}")
    listbox.insert(tk.END, f"Movie: {movie}")
    listbox.insert(tk.END, f"Actor: {actor}")
    listbox.insert(tk.END, f"Character Name: {role}")
    listbox.insert(tk.END, f"Role Type: {roleType}")

def selected_id(drop, records):
    index = drop.current()

    if index == -1:
        return None
    return records[index][0]

def casts_main_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Cast Records", background="#f7eed5", font=("Futura", 75, 'bold'), foreground = "#c7b332")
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

    text = tk.Label(frame, text="Cast Records - Add", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")
    movie_records, movies = c.get_movies()
    actor_records, actors = c.get_actors()

    text_movie = tk.Label(frame, text="Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_movie.place(relx=0.13, rely=0.2)
    movie_drop = ttk.Combobox(frame, values=movies, font=("Futura", 25, 'bold'), state='readonly')
    movie_drop.place(relx=0.133, rely=0.27, relwidth=0.73, height=50)

    # Actor Layout
    text_actor = tk.Label(frame, text="Actor / Actress", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_actor.place(relx=0.13, rely=0.38)
    actor_drop = ttk.Combobox(frame, values=actors, font=("Futura", 25, 'bold'), state='readonly')
    actor_drop.place(relx=0.133, rely=0.45, relwidth=0.73, height=50)

    # Character Name Layout
    text_character = tk.Label(frame, text="Character Name", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_character.place(relx=0.13, rely=0.56)
    character = ttk.Combobox(frame, font=("Futura", 25, 'bold'))
    character.place(relx=0.133, rely=0.63, relwidth=0.3, height=50)

    # Role Type Layout
    text_type = tk.Label(frame, text="Role Type", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_type.place(relx=0.57, rely=0.56)
    type_drop = ttk.Combobox(frame, values=role_types, font=("Futura", 25, 'bold'), state='readonly')
    type_drop.place(relx=0.57, rely=0.63, relwidth=0.29, height=50)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground="#d1c92a", command=lambda:casts_main_menu(frame=frame))
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground="#d1c92a", command=lambda:add_record_connect(movie_drop, movie_records, actor_drop, actor_records, character, type_drop))
    back.place(relx=0.25, rely = 0.9, anchor="center", relwidth=0.40, height=75)
    add.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

    def add_record_connect(movie_drop, movie_records, actor_drop, actor_records, character, role_type):
        movieID = selected_id(movie_drop, movie_records)
        actorID = selected_id(actor_drop, actor_records)
        if not c.add_cast(movieID, actorID, character, role_type):
            return
        movie_drop.set('')
        actor_drop.set('')
        character.delete(0, tk.END)
        role_type.set('')
        tk.messagebox.showinfo(message="Successfully added new Cast Record")

def casts_update_menu(frame):
    driver.clear_frame(frame)
    text = tk.Label(frame, text="Casts Records - Update", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    records, casts = c.get_casts()
    movie_records, movies = c.get_movies()
    actor_records, actors = c.get_actors()
    update_ID = None

    def select_cast(event):
        index = id_drop.current()
        castID = records[index][0]
        nonlocal update_ID
        update_ID = castID
        show_attributes(features, castID)

    def update_record_connect():
        nonlocal update_ID, records, casts
        movieID = selected_id(movie_drop, movie_records)
        actorID = selected_id(actor_drop, actor_records)

        if not c.update_cast(update_ID, movieID, actorID, character, type_drop):
            return

        # Reset the inputs
        movie_drop.set('')
        actor_drop.set('')
        character.delete(0, tk.END)
        type_drop.set('')
        features.delete(0, tk.END)
        update_ID = None

        records, casts = c.get_casts()

        id_drop['values'] = casts
        id_drop.set('')

        tk.messagebox.showinfo(message="Successfully updated the Cast Record")

    text_id = tk.Label(frame, text="Choose a Cast Record", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=casts, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_cast)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.40)

    # Current attributes of the selected Cast Record
    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.07, rely=0.35)
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.place(relx=0.07, rely=0.42, relwidth=0.40, relheight=0.38)

    # Movie field layout
    text_movie=tk.Label(frame, text="Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_movie.place(relx=0.58, rely=0.2)
    movie_drop = ttk.Combobox(frame, values=movies, font=("Futura", 20, 'bold'), state='readonly')
    movie_drop.set('')
    movie_drop.place(relx=0.584, rely=0.27, relwidth=0.35, height=35)

    # Actor field layout
    text_actor=tk.Label(frame, text="Actor or Actress", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_actor.place(relx=0.58, rely=0.32)
    actor_drop = ttk.Combobox(frame, values=actors, font=("Futura", 20, 'bold'), state='readonly')
    actor_drop.set('')
    actor_drop.place(relx=0.584, rely=0.39, relwidth=0.35, height=35)

    # Character Name field layout
    text_character=tk.Label(frame, text="Character Name", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_character.place(relx=0.58, rely=0.44)
    character = ttk.Entry(frame, font=("Futura", 20, 'bold'))
    character.place(relx=0.584, rely=0.51, relwidth=0.35, height=35)

    # Role Type field layout
    text_type=tk.Label(frame, text="Role Type", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_type.place(relx=0.58, rely=0.56)
    type_drop = ttk.Combobox(frame, values=role_types, font=("Futura", 20, 'bold'), state='readonly')
    type_drop.set('')
    type_drop.place(relx=0.584, rely=0.63, relwidth=0.35, height=35)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground="#d1c92a", command=lambda:casts_main_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground="#d1c92a", command=update_record_connect)
    back.place(relx=0.25, rely = 0.90, anchor="center", relwidth=0.40, height=75)
    update.place(relx=0.76, rely=0.90, anchor="center", relwidth=0.39, height=75)

def casts_delete_menu(frame):
    driver.clear_frame(frame)

    text=tk.Label(frame, text="Casts Records - Delete", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.50, rely=0.13, anchor="center")

    records, casts = c.get_casts()
    deleteID = None

    def select_cast(event):
        index = id_drop.current()
        castID = records[index][0]
        nonlocal deleteID
        deleteID = castID
        show_attributes(features, castID)

    def delete_record_connect():
        nonlocal deleteID, records, casts

        if not c.delete_cast(deleteID):
            return
        features.delete(0, tk.END)
        records, casts = c.get_casts()
        deleteID = None

        id_drop['values'] = casts
        id_drop.set('')

        tk.messagebox.showinfo(message="Successfully deleted the Cast Record")

    text_id = tk.Label(frame, text="Choose a Cast Record", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=casts, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_cast)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.40)

    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.53, rely=0.2)
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.place(relx=0.53, rely=0.27, relwidth=0.403, relheight=0.47)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: casts_main_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=delete_record_connect)
    back.place(relx=0.25, rely=0.90, anchor="center", relwidth=0.40, height=75)
    delete.place(relx=0.76, rely=0.90, anchor="center", relwidth=0.39, height=75)

def casts_view_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Cast Records - View", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.50, rely=0.13, anchor="center")

    filters = ["Cast ID", "Role Type"]
    filter_field = None

    def select_filter(event):
        filter_choice = filter_drop.get()
        filter_view(filter_choice)

    def filter_view(filter_val):
        driver.clear_frame(filter_frame)
        nonlocal filter_field

        if (filter_val == "Cast ID"):
            ids = c.get_ids()
            text_castID = tk.Label(filter_frame, text="Cast ID", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_castID.place(relx=0.06, rely=0.1)
            castID=ttk.Combobox(filter_frame, values=ids, font=("Futura", 13, 'bold'))
            castID.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field=castID

        elif (filter_val=="Role Type"):
            text_type=tk.Label(filter_frame, text="Role Type", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_type.place(relx=0.06, rely=0.10)
            type_drop=ttk.Combobox(filter_frame, values=role_types, font = ("Futura", 13, 'bold'), state='readonly')
            type_drop.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field=type_drop

    def view_action():
        if filter_field is None:
            view_record_connect(records, filter_drop.get())
        else:
            condition = filter_field.get().strip()
            view_record_connect(records, filter_drop.get(), condition)

    def clear_action():
        nonlocal filter_field
        filter_field = None
        remove_filter(filter_frame, filter_drop)

    text_filter = tk.Label(frame, text="Choose a Filter", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_filter.place(relx=0.03, rely=0.2)
    filter_drop = ttk.Combobox(frame, values=filters, font=("Futura", 13, 'bold'), state='readonly')
    filter_drop.set('')
    filter_drop.bind("<<ComboboxSelected>>", select_filter)
    filter_drop.place(relx=0.03, rely=0.27, relwidth=0.24, height=30)

    filter_frame = tk.Frame(frame, background="#f7eed5")
    filter_frame.place(relx=0.0, rely=0.33, relwidth=0.50, relheight=0.40)

    text_records = tk.Label(frame, text="Records", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_records.place(relx=0.59, rely=0.2)
    table_frame = tk.Frame(frame, background="black")
    table_frame.place(relx=0.34, rely=0.27, relwidth=0.63, relheight=0.50)

    records = ttk.Treeview(table_frame, columns=('id', 'movie', 'actor', 'character', 'type'), show='headings')
    records.heading('id', text="CastID")
    records.heading('movie', text = "Movie")
    records.heading('actor', text="Actor / Actress")
    records.heading('character', text = "Character Name")
    records.heading('type', text="Role Type")
    records.column('id', width = 60)
    records.column('movie', width=180)
    records.column('actor', width = 160)
    records.column('character', width=150)
    records.column('type', width = 100)
    records.place(relx=0, rely=0, relwidth=1, relheight=1)

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command = records.xview)
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=records.yview)
    y_scroll.pack(side="right", fill="y")
    records.configure(xscrollcommand=x_scroll.set, yscrollcommand = y_scroll.set)

    clear = tk.Button(frame, text="Clear Filter", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground="#d1c92a", command=clear_action)
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: casts_main_menu(frame=frame))
    view = tk.Button(frame, text="View", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=view_action)
    clear.place(relx=0.15, rely=0.73, anchor="center", relwidth=0.13, height=38)
    back.place(relx=0.25, rely=0.90, anchor="center", relwidth= 0.40, height=75)
    view.place(relx=0.76, rely=0.90, anchor="center", relwidth=0.39, height=75)

def remove_filter(filter_frame, drop_down):
    driver.clear_frame(filter_frame)
    drop_down.set('')

def view_record_connect(table, filter_val, condition=None):
    records = c.view_cast(filter_val, condition)

    if records is False:
        return
    table.delete(*table.get_children())

    for record in records:
        table.insert('', tk.END, values=record)



