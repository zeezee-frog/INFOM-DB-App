import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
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

    text = tk.Label(frame, text="Cast Records (Add)", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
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

# 2. Connector Function for GUI and Add Logic
def add_record_connect(name, nationality, birth, gender):
    if not a.add_actor(name, nationality, birth, gender):
        return    
    
    # Clears the fields in the GUI
    name.delete(0, tk.END)
    nationality.delete(0, tk.END)
    birth.delete(0, tk.END)
    gender.set('')

    messagebox.showinfo(message="Successfully added new Actor Record")


def casts_update_menu(frame):
    driver.clear_frame(frame)
    text = tk.Label(frame, text="Casts Records (Update)", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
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

    # 2. Inner Connector Function for GUI and Update Logic
    def update_record_connect(actID, name, nationality, birth, gender, drop, listbox):
        if not a.update_actor(actID, name, nationality, birth, gender):
            return

        nonlocal records, actors
        
        # Clears all input
        name.delete(0, tk.END)
        nationality.delete(0, tk.END)
        birth.delete(0, tk.END)
        gender.set('')
        drop.set('')
        listbox.delete(0, tk.END)

        records, actors = a.get_actors()

        id_drop['values'] = actors
        id_drop.set('')

        messagebox.showinfo(message="Successfully updated the Actor Record")

    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=casts, font=("Futura", 20, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_cast)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.40, height=35)

    # Current attributes of the selected Cast Record
    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.07, rely=0.35)
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.place(relx=0.07, rely=0.42, relwidth=0.4, relheight=0.38)

    # Name entry field layout
    text_name = tk.Label(frame, text="Name", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_name.place(relx=0.58, rely=0.2)
    name = tk.Entry(frame, font=("Futura", 20, 'bold'))
    name.place(relx=0.584, rely=0.27, relwidth=.35, height=35)

    # Nationality field layout
    text_nationality = tk.Label(frame, text="Nationality", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_nationality.place(relx=0.58, rely=0.32)
    nationality = tk.Entry(frame, font=("Futura", 20, 'bold'))
    nationality.place(relx=0.584, rely=0.39, relwidth=.35, height=35)

    # Birth Date field layout
    text_birth = tk.Label(frame, text="Birth Date (YYYY-MM-DD)", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_birth.place(relx=0.58, rely=0.44)
    birth = tk.Entry(frame, font=("Futura", 20, 'bold'))
    birth.place(relx=0.584, rely=0.51, relwidth=.35, height=35)

    # Gender field layout
    genders = ["M", "F"]
    text_gender = tk.Label(frame, text="Gender", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_gender.place(relx=0.58, rely=0.56)
    gender_drop = ttk.Combobox(frame, values=genders, font=("Futura", 20, 'bold'), state='readonly')
    gender_drop.set('')
    gender_drop.place(relx=0.584, rely=0.63, relwidth=.35, height=35)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: update_record_connect(updID, name, nationality, birth, gender_drop, id_drop, features))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    update.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)


    records, casts = c.get_casts()
    deleteID = None

    def select_cast(event):
        index = id_drop.current()
        castID = records[index][0]
        nonlocal deleteID
        deleteID = castID
        show_attributes(features, castID)

    def delete_record_connect():
        nonlocal dltID, records, actors
        
        if not a.delete_actor(dltID):
            return

        features.delete(0, tk.END)
        records, casts = c.get_casts()
        deleteID = None

        id_drop['values'] = casts
        id_drop.set('')

        messagebox.showinfo(message="Successfully deleted the Actor Record")


    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=casts, font=("Futura", 20, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_cast)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.40, height=35)

    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.53, rely=0.2)
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.place(relx=0.53, rely=0.27, relwidth=0.403, relheight=0.47)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: casts_main_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=delete_record_connect)
    back.place(relx=0.25, rely=0.90, anchor="center", relwidth=0.40, height=75)
    delete.place(relx=0.76, rely=0.90, anchor="center", relwidth=0.39, height=75)

""" FUNCTIONS RELATED TO VIEWING AN ACTOR RECORD  """
# 1. Actor View Menu GUI
def actors_view_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Cast Records (View)", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.50, rely=0.13, anchor="center")

    # Choose how to filter
    filters = ["Number of Awards", "Number of Movies", "Winner from a Specific Organization"]
    filter_field = None

    def select_filter(event):
        filter_choice = filter_drop.get()
        filter_view(filter_choice)

    def filter_view(filter_val):
        driver.clear_frame(filter_frame)
        nonlocal filter_field

        if (filter_val == "Number of Awards"):
            # Num of Awards Filter
            text_numAwards = tk.Label(filter_frame, text="No. of Awards Won", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_numAwards.place(relx=0.06, rely=0.1)
            numAwards = tk.Entry(filter_frame, font=("Futura", 13, 'bold'))
            numAwards.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)
        
            filter_field = numAwards

        elif (filter_val == "Number of Movies"):
            # Num of Movies Filter
            text_numMovies = tk.Label(filter_frame, text="No. of Movies", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_numMovies.place(relx=0.06, rely=0.1)
            numMovies = tk.Entry(filter_frame, font=("Futura", 13, 'bold'))
            numMovies.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field = numMovies
            
        elif (filter_val == "Winner from a Specific Organization"):
            # Awards Organization Filter
            orgs = a.get_orgs()    # TO DO: Create function to get the current DISTINCT organizations in Awards table
            text_org = tk.Label(filter_frame, text="Awarding Organization", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_org.place(relx=0.06, rely=0.1)
            org_drop = ttk.Combobox(filter_frame, values=orgs, font=("Futura", 13, 'bold'), state='readonly')
            org_drop.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)
            
            filter_field = org_drop

    def view_action():  # Action for when view button is clicked
        if filter_field is None:
            view_record_connect(records, filter_drop.get())
        else:
            condition = filter_field.get().strip()
            view_record_connect(records, filter_drop.get(), condition)

    def clear_action(): # Action for when clear button is clicked
        nonlocal filter_field
        filter_field = None
        remove_filter(filter_frame, filter_drop)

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
    table_frame.place(relx=0.34, rely=0.27, relwidth=0.63, relheight=0.5)

    # Table to display retrieved data
    records = ttk.Treeview(table_frame, columns=('id', 'name', 'awrds', 'movs', 'org', 'nationality', 'birth', 'gender'), show='headings')  # Table to display the retrieved data
    records.heading('id', text="ActorID")
    records.heading('name', text="Name")
    records.heading('awrds', text="No. of Awards Won")
    records.heading('movs', text="No. of Casted Movies")
    records.heading('org', text="Organization")
    records.heading('nationality', text="Nationality")
    records.heading('birth', text="Birthdate")
    records.heading('gender', text="Gender")
    records.configure(displaycolumns=('id', 'name', 'nationality', 'birth', 'gender'))  # Default columns to be displayed with no filter
    records.place(relx=0, rely=0, relwidth=1, relheight=1)

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=records.xview)   # Horizontal scrollbar for Table
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=records.yview)     # Vertical scrollbar for Table
    y_scroll.pack(side="right", fill="y")
    
    # Buttons
    clear = tk.Button(frame, text="Clear Filter", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=clear_action)
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    view = tk.Button(frame, text="View", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=view_action)
    clear.place(relx=0.15, rely=0.73, anchor="center", relwidth=0.13, height=38)
    back.place(relx=0.25, rely=0.90, anchor="center", relwidth= 0.40, height=75)
    view.place(relx=0.76, rely=0.90, anchor="center", relwidth=0.39, height=75)

# Helper function that clears the filter frame
def remove_filter(filter_frame, drop_down):
    driver.clear_frame(filter_frame)
    drop_down.set('')

# 2. Connector Function for GUI and View Logic
def view_record_connect(table, filter_val, condition=None):
    records = a.view_actor(filter_val, condition)

    if type(records) == list and not records:   # Case for when no record is retrieved
        table.delete(*table.get_children())
        return
    elif not records:
        return
    
    # Clears any previous data in the table
    table.delete(*table.get_children())

    # Configures the shown headings in the table
    if filter_val == '':
        table.configure(displaycolumns=('id', 'name', 'nationality', 'birth', 'gender'))
    elif filter_val == "Number of Awards":
        table.configure(displaycolumns=('id', 'name', 'awrds', 'nationality', 'birth', 'gender'))
    elif filter_val == "Number of Movies":
        table.configure(displaycolumns=('id', 'name', 'movs', 'nationality', 'birth', 'gender'))
    elif filter_val == "Winner from a Specific Organization":
        table.configure(displaycolumns=('id', 'name', 'org', 'nationality', 'birth', 'gender'))


    # Inserts relevant records to the table
    if filter_val == '':
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'name', records[i][1])
            table.set(idx, 'nationality', records[i][2])
            table.set(idx, 'birth', records[i][3])
            table.set(idx, 'gender', records[i][4])
            
    elif filter_val == "Number of Awards":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'name', records[i][1])
            table.set(idx, 'awrds', records[i][2])
            table.set(idx, 'nationality', records[i][3])
            table.set(idx, 'birth', records[i][4])
            table.set(idx, 'gender', records[i][5])

    elif filter_val == "Number of Movies":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'name', records[i][1])
            table.set(idx, 'movs', records[i][2])
            table.set(idx, 'nationality', records[i][3])
            table.set(idx, 'birth', records[i][4])
            table.set(idx, 'gender', records[i][5])
            
    elif filter_val == "Winner from a Specific Organization":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'name', records[i][1])
            table.set(idx, 'org', records[i][2])
            table.set(idx, 'nationality', records[i][3])
            table.set(idx, 'birth', records[i][4])
            table.set(idx, 'gender', records[i][5])
