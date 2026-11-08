import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m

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
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')  # TO ADD: command to save record in database
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    add.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def actors_update_menu(frame):
    driver.clear_frame(frame)
    
    text = tk.Label(frame, text="Actor Records - Update", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    # ID Drop Down
    actors = [1, 2, 3]    # TO ADD: Function that fills this in with Actor names from the table
    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=actors, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.4)

    # Current attributes of selected Actor
    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.07, rely=0.35)
    # TO ADD: Function that will place the attributes of an actor in the listbox below
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.insert(tk.END, "* to be done *")
    features.place(relx=0.07, rely=0.42, relwidth=0.4, relheight=0.38)

    # Name entry field layout
    text_name = tk.Label(frame, text="Name", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_name.place(relx=0.58, rely=0.2)
    name = tk.Entry(frame, font=("Futura", 25, 'bold'))
    name.place(relx=0.584, rely=0.27, relwidth=.35, height=35)

    # Nationality field layout
    text_nationality = tk.Label(frame, text="Nationality", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_nationality.place(relx=0.58, rely=0.32)
    nationality = tk.Entry(frame, font=("Futura", 25, 'bold'))
    nationality.place(relx=0.584, rely=0.39, relwidth=.35, height=35)

    # Birth Date field layout
    text_birth = tk.Label(frame, text="Birth Date (YYYY-MM-DD)", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_birth.place(relx=0.58, rely=0.44)
    birth = tk.Entry(frame, font=("Futura", 25, 'bold'))
    birth.place(relx=0.584, rely=0.51, relwidth=.35, height=30)

    # Gender field layout
    genders = ["M", "F"]
    text_gender = tk.Label(frame, text="Gender", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_gender.place(relx=0.58, rely=0.56)
    gender_drop = ttk.Combobox(frame, values=genders, font=("Futura", 30, 'bold'), state='readonly')
    gender_drop.place(relx=0.584, rely=0.63, relwidth=.35, height=30)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')  # TO ADD: command to save updates in database
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    update.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def actors_delete_menu(frame):
    driver.clear_frame(frame)
        
    text = tk.Label(frame, text="Actor Records - Delete", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")
    
    # ID Drop Down
    actors = [1, 2, 3]    # TO ADD: Function that fills this in with Actor names from the table
    text_id = tk.Label(frame, text="Choose an Actor", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    id_drop = ttk.Combobox(frame, values=actors, font=("Futura", 30, 'bold'), state='readonly')
    id_drop.place(relx=0.07, rely=0.27, relwidth=0.4)

    # Current attributes of selected Actor
    text_features = tk.Label(frame, text="Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.53, rely=0.2)
    # TO ADD: Function that will place the attributes of an actor in the listbox below
    features = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    features.insert(tk.END, "* to be done *")
    features.place(relx=0.53, rely=0.27, relwidth=0.403, relheight=0.47)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')  # TO ADD: command to delete record in database
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    delete.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def actors_view_menu(frame):
    driver.clear_frame(frame)
            
    text = tk.Label(frame, text="Actor Records - View", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    # Choose how to filter
    filters = ["Number of Awards", "Number of Movies", "Winner from a Specific Organization"]
    text_filter = tk.Label(frame, text="Choose a Filter", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_filter.place(relx=0.07, rely=0.2)
    filter_drop = ttk.Combobox(frame, values=filters, font=("Futura", 20, 'bold'), state='readonly')
    filter_drop.place(relx=0.07, rely=0.27, relwidth=0.4, height=40)
    
    # Filter frame used to hold the text entry depending on what filter the user chooses
    filter_frame = tk.Frame(frame, background="#f7eed5")
    filter_frame.place(relx=0.0, rely=0.33, relwidth=0.5, relheight=0.4)

    # Records
    text_records = tk.Label(frame, text="Records", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_records.place(relx=0.57, rely=0.2)
    records = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    records.insert(tk.END, "* to be done *")
    records.place(relx=0.57, rely=0.27, relwidth=0.37, relheight=0.5)
    
    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: actors_main_menu(frame=frame))
    view = tk.Button(frame, text="View", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a')  # TO ADD: command to view record in database
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    view.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

# INCOMPLETE (still working out the logic with comboboxes)
def filter_view(filter_frame, filter_val):
    driver.clear_frame(filter_frame)

    if (filter_val == "Number of Awards"):
        # Num of Awards Filter
        text_numAwards = tk.Label(filter_frame, text="No. of Awards Won", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
        text_numAwards.place(relx=0.07, rely=0)
        numAwards = tk.Entry(filter_frame, font=("Futura", 25, 'bold'))
        numAwards.place(relx=0.07, rely=0.1, relwidth=0.70, height=40)
    elif (filter_val == "Number of Movies"):
        # Num of Movies Filter
        text_numMovies = tk.Label(filter_frame, text="No. of Movies", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
        text_numMovies.place(relx=0.07, rely=0)
        numMovies = tk.Entry(filter_frame, font=("Futura", 25, 'bold'))
        numMovies.place(relx=0.07, rely=0.1, relwidth=0.70, height=40)
    elif (filter_val == "Winner from a Specific Organization"):
        # Awards Organization Filter
        orgs = [1, 2, 3]    # TO DO: Create function to get the current DISTINCT organizations in Awards table
        text_org = tk.Label(filter_frame, text="Awarding Organization", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
        text_org.place(relx=0.07, rely=0)
        org_drop = ttk.Combobox(filter_frame, values=orgs, font=("Futura", 25, 'bold'))
        org_drop.place(relx=0.07, rely=0.1, relwidth=0.70, height=40)