import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m
import actor_logic as a

# Helper function to show attributes of a record
def show_attributes(listbox, actorID):
    listbox.delete(0, tk.END)

    actID, name, nationality, birth, gender = a.get_attributes(actorID)

    listbox.insert(tk.END, f"ID: {actID}")
    listbox.insert(tk.END, f"Name: {name}")
    listbox.insert(tk.END, f"Nationality: {nationality}")
    listbox.insert(tk.END, f"Birthdate: {birth}")
    listbox.insert(tk.END, f"Gender: {gender}")
    

def actors_main_menu(frame):
    # Clears frame
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Actor Records", background="#f7eed5", font=("Futura", 75, 'bold'), foreground="#c7b332")
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_add_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_update_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_delete_menu(frame=frame))
    view = tk.Button(frame, text="View Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_view_menu(frame=frame))
    back = tk.Button(frame, text="Back to Main Menu", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: m.main_menu(frame=frame))

    text.place(relx=0.5, rely=0.13, anchor="center")
    add.place(relx=0.26, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    update.place(relx=0.74, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    delete.place(relx=0.26, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    view.place(relx=0.74, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    back.place(relx=0.5, rely=0.86, anchor="center", relwidth=0.93, relheight=0.2)

""" FUNCTIONS RELATED TO ADDING AN ACTOR RECORD  """
# 1. Actor Add Menu GUI
def actors_add_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Actor Records - Add", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    # Name entry field layout
    text_name = tk.Label(frame, text="Name of Actor/Actress", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_name.place(relx=0.13, rely=0.2)
    name = tk.Entry(frame, font=("Futura", 25, 'bold'))
    name.place(relx=0.133, rely=0.27, relwidth=.73, height=50)

    # Nationality field layout
    text_nationality = tk.Label(frame, text="Nationality of Actor/Actress", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_nationality.place(relx=0.13, rely=0.38)
    nationality = tk.Entry(frame, font=("Futura", 25, 'bold'))
    nationality.place(relx=0.133, rely=0.45, relwidth=.73, height=50)

    # Birth Date field layout
    text_birth = tk.Label(frame, text="Birth Date (YYYY-MM-DD)", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_birth.place(relx=0.13, rely=0.56)
    birth = tk.Entry(frame, font=("Futura", 25, 'bold'))
    birth.place(relx=0.133, rely=0.63, relwidth=.3, height=50)

    # Gender field layout
    genders = ["M", "F"]
    text_gender = tk.Label(frame, text="Gender", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_gender.place(relx=0.57, rely=0.56)
    gender_drop = ttk.Combobox(frame, values=genders, font=("Futura", 30, 'bold'), state='readonly')
    gender_drop.place(relx=0.57, rely=0.63, relwidth=.29, height=50)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: add_record_connect(name, nationality, birth, gender_drop))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    add.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

# 2. Connector Function for GUI and Add Logic
def add_record_connect(name, nationality, birth, gender):
    a.add_actor(name, nationality, birth, gender)    
    
    # Clears the fields in the GUI
    name.delete(0, tk.END)
    nationality.delete(0, tk.END)
    birth.delete(0, tk.END)
    gender.set('')


""" FUNCTIONS RELATED TO UPDATING AN ACTOR RECORD  """
# 1. Actor Update Menu GUI
def actors_update_menu(frame):
    driver.clear_frame(frame)
    
    text = tk.Label(frame, text="Actor Records - Update", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    # ID Drop Down
    records, actors = a.get_actors()
    updID = None

    def select_actor(event):
        index = id_drop.current()
        actorID = records[index][0]
        nonlocal updID
        updID = actorID
        show_attributes(features, actorID)

    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=actors, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_actor)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.4)

    # Current attributes of selected Actor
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

# 2. Connector Function for GUI and Update Logic
def update_record_connect(actID, name, nationality, birth, gender, drop, listbox):
    if actID is None:
        return

    a.update_actor(actID, name, nationality, birth, gender)

    # Clears all input
    name.delete(0, tk.END)
    nationality.delete(0, tk.END)
    birth.delete(0, tk.END)
    gender.set('')
    drop.set('')
    listbox.delete(0, tk.END)


""" FUNCTIONS RELATED TO DELETING AN ACTOR RECORD  """
# 1. Actor Delete Menu GUI
def actors_delete_menu(frame):
    driver.clear_frame(frame)
        
    text = tk.Label(frame, text="Actor Records - Delete", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")
    
    # ID Drop Down
    records, actors = a.get_actors()  # records store tuples of (ActorID, Name), actors stores just the Name 
    dltID = None

    def select_actor(event):
        index = id_drop.current()
        actorID = records[index][0]
        nonlocal dltID
        dltID = actorID
        show_attributes(features, actorID)

    # 2. Inner Connector Function for GUI and Delete Logic
    def delete_record_connect():
        nonlocal dltID, records, actors
        
        if dltID is None:
            features.delete(0, tk.END)
            features.insert(tk.END, "No chosen actor to delete")
            return

        a.delete_actor(dltID)

        features.delete(0, tk.END)
        records, actors = a.get_actors()
        dltID = None

        id_drop['values'] = actors
        id_drop.set('')


    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=actors, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.bind("<<ComboboxSelected>>", select_actor)
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.4)

    # Current attributes of selected Actor
    text_features = tk.Label(frame, text="Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.53, rely=0.2)
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.place(relx=0.53, rely=0.27, relwidth=0.403, relheight=0.47)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=delete_record_connect)  # TO ADD: command to delete record in database
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    delete.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)


""" FUNCTIONS RELATED TO VIEWING AN ACTOR RECORD  """
def actors_view_menu(frame):
    driver.clear_frame(frame)
            
    text = tk.Label(frame, text="Actor Records - View", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")


    # Choose how to filter
    filters = ["Number of Awards", "Number of Movies", "Winner from a Specific Organization"]
    condition = None

    def select_filter(event):   # Function that allows an input from the Combobox to be immediately retrieved
        filter_choice = filter_drop.get()
        filter_view(filter_choice)

    # Helper function that shows the different options for filter when viewing
    def filter_view(filter_val):
        driver.clear_frame(filter_frame)
        nonlocal condition

        if (filter_val == "Number of Awards"):
            # Num of Awards Filter
            text_numAwards = tk.Label(filter_frame, text="No. of Awards Won", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_numAwards.place(relx=0.06, rely=0.1)
            numAwards = tk.Entry(filter_frame, font=("Futura", 10, 'bold'))
            numAwards.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)
        
            condition = numAwards.get()

        elif (filter_val == "Number of Movies"):
            # Num of Movies Filter
            text_numMovies = tk.Label(filter_frame, text="No. of Movies", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_numMovies.place(relx=0.06, rely=0.1)
            numMovies = tk.Entry(filter_frame, font=("Futura", 10, 'bold'))
            numMovies.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            condition = numAwards.get()
            
        elif (filter_val == "Winner from a Specific Organization"):
            # Awards Organization Filter
            orgs = [1, 2, 3]    # TO DO: Create function to get the current DISTINCT organizations in Awards table
            text_org = tk.Label(filter_frame, text="Awarding Organization", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_org.place(relx=0.06, rely=0.1)
            org_drop = ttk.Combobox(filter_frame, values=orgs, font=("Futura", 10, 'bold'), state='readonly')
            org_drop.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)
            
            condition = numAwards.get()


    text_filter = tk.Label(frame, text="Choose a Filter", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_filter.place(relx=0.03, rely=0.2)
    filter_drop = ttk.Combobox(frame, values=filters, font=("Futura", 10, 'bold'), state='readonly')
    filter_drop.set('')
    filter_drop.bind("<<ComboboxSelected>>", select_filter)     # Allows an input from the Combobox to be immediately retrieved
    filter_drop.place(relx=0.03, rely=0.27, relwidth=0.24, height=30)
    
    # Filter frame used to hold the text entry depending on what filter the user chooses
    filter_frame = tk.Frame(frame, background="#f7eed5")
    filter_frame.place(relx=0.0, rely=0.33, relwidth=0.5, relheight=0.4)

    # Records
    text_records = tk.Label(frame, text="Records", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_records.place(relx=0.59, rely=0.2)

    # Table frame to hold the table and scroll bars
    table_frame = tk.Frame(frame, background="black")
    table_frame.place(relx=0.34, rely=0.27, relwidth=0.63, relheight=0.5)

    records = ttk.Treeview(table_frame, columns=('id', 'name', 'nationality', 'birth', 'gender'), show='headings')  # Table to display the retrieved data
    records.heading('id', text="ActorID")
    records.heading('name', text="Name")
    records.heading('nationality', text="Nationality")
    records.heading('birth', text="Birthdate")
    records.heading('gender', text="Gender")
    records.place(relx=0, rely=0, relwidth=1, relheight=1)

    x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=records.xview)   # Horizontal scrollbar
    x_scroll.pack(side="bottom", fill="x")
    y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=records.yview)     # Vertical scrollbar
    y_scroll.pack(side="right", fill="y")
    
    # Buttons
    clear = tk.Button(frame, text="Clear Filter", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: remove_filter(filter_frame, filter_drop))
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    view = tk.Button(frame, text="View", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: view_record_connect(records, filter_drop.get(), condition))
    clear.place(relx=0.15, rely=0.73, anchor="center", relwidth=0.13, height=38)
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    view.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

# Helper function that removes the chosen filter
def remove_filter(filter_frame, drop_down):
    driver.clear_frame(filter_frame)
    drop_down.set('')

def view_record_connect(table, filter_val, condition=None):
    # Clears any previous data in the table
    table.delete(*table.get_children())

    records = a.view_actor(filter_val, condition)

    # Inserts relevant records to the table
    for i in range(len(records)):
        record = (records[i][0], records[i][1], records[i][2], records[i][3], records[i][4])
        table.insert(parent='', index=i, values=record)