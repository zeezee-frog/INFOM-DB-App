# award_record.py

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

import driver as driver
import main_menu as m
import award_logic as a


award_types = [
    "Critics",
    "Festival",
    "Industry",
    "Audience"
]

recipient_types = [
    "Actor",
    "Movie"
]


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def selected_id(drop, records):

    index = drop.current()

    if index == -1:
        return None

    return records[index][0]


def show_attributes(listbox, awardID):

    listbox.delete(0, tk.END)

    record = a.get_attributes(awardID)

    if not record:
        return

    (
        awardID,
        category,
        award_type,
        organization,
        year,
        actorID,
        movieID,
        assocMovieID
    ) = record

    listbox.insert(tk.END, f"Award ID: {awardID}")
    listbox.insert(tk.END, f"Category: {category}")
    listbox.insert(tk.END, f"Type: {award_type}")
    listbox.insert(tk.END, f"Organization: {organization}")
    listbox.insert(tk.END, f"Year: {year}")
    listbox.insert(tk.END, f"Recipient Actor ID: {actorID}")
    listbox.insert(tk.END, f"Recipient Movie ID: {movieID}")
    listbox.insert(tk.END, f"Associated Movie ID: {assocMovieID}")


# ==================================================
# MAIN MENU
# ==================================================

def awards_main_menu(frame):

    driver.clear_frame(frame)

    text = tk.Label(
        frame,
        text="Award Records",
        background="#f7eed5",
        font=("Futura", 75, 'bold'),
        foreground="#c7b332"
    )

    add = tk.Button(
        frame,
        text="Add Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78',
        activeforeground='#d1c92a',
        command=lambda: awards_add_menu(frame)
    )

    update = tk.Button(
        frame,
        text="Update Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78',
        activeforeground='#d1c92a',
        command=lambda: awards_update_menu(frame)
    )

    delete = tk.Button(
        frame,
        text="Delete Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78',
        activeforeground='#d1c92a',
        command=lambda: awards_delete_menu(frame)
    )

    view = tk.Button(
        frame,
        text="View Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78',
        activeforeground='#d1c92a',
        command=lambda: awards_view_menu(frame)
    )

    back = tk.Button(
        frame,
        text="Back to Main Menu",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78',
        activeforeground='#d1c92a',
        command=lambda: m.main_menu(frame)
    )

    text.place(relx=0.5, rely=0.13, anchor="center")

    add.place(
        relx=0.26,
        rely=0.38,
        anchor="center",
        relwidth=0.45,
        relheight=0.2
    )

    update.place(
        relx=0.74,
        rely=0.38,
        anchor="center",
        relwidth=0.45,
        relheight=0.2
    )

    delete.place(
        relx=0.26,
        rely=0.62,
        anchor="center",
        relwidth=0.45,
        relheight=0.2
    )

    view.place(
        relx=0.74,
        rely=0.62,
        anchor="center",
        relwidth=0.45,
        relheight=0.2
    )

    back.place(
        relx=0.5,
        rely=0.86,
        anchor="center",
        relwidth=0.93,
        relheight=0.2
    )


# ==================================================
# ADD AWARD
# ==================================================

def awards_add_menu(frame):

    driver.clear_frame(frame)

    actor_records, actors = a.get_actors()
    movie_records, movies = a.get_movies()

    text = tk.Label(
        frame,
        text="Award Records - Add",
        background="#f7eed5",
        font=("Futura", 50, 'bold'),
        foreground="#c7b332"
    )

    text.place(relx=0.5, rely=0.08, anchor="center")

    category_text = tk.Label(
        frame,
        text="Award Category",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    category_text.place(relx=0.07, rely=0.16)

    category = tk.Entry(
        frame,
        font=("Futura", 20, 'bold')
    )

    category.place(
        relx=0.07,
        rely=0.23,
        relwidth=0.35,
        height=40
    )

    type_text = tk.Label(
        frame,
        text="Award Type",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    type_text.place(relx=0.55, rely=0.16)

    type_drop = ttk.Combobox(
        frame,
        values=award_types,
        state='readonly',
        font=("Futura", 18, 'bold')
    )

    type_drop.place(
        relx=0.55,
        rely=0.23,
        relwidth=0.30,
        height=40
    )

    org_text = tk.Label(
        frame,
        text="Organization",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    org_text.place(relx=0.07, rely=0.34)

    organization = tk.Entry(
        frame,
        font=("Futura", 20, 'bold')
    )

    organization.place(
        relx=0.07,
        rely=0.41,
        relwidth=0.35,
        height=40
    )

    year_text = tk.Label(
        frame,
        text="Year",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    year_text.place(relx=0.55, rely=0.34)

    year = tk.Entry(
        frame,
        font=("Futura", 20, 'bold')
    )

    year.place(
        relx=0.55,
        rely=0.41,
        relwidth=0.30,
        height=40
    )

    recipient_type_text = tk.Label(
        frame,
        text="Recipient Type",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    recipient_type_text.place(relx=0.07, rely=0.52)

    recipient_type = ttk.Combobox(
        frame,
        values=recipient_types,
        state='readonly',
        font=("Futura", 18, 'bold')
    )

    recipient_type.place(
        relx=0.07,
        rely=0.59,
        relwidth=0.35,
        height=40
    )

    recipient_frame = tk.Frame(
        frame,
        background="#f7eed5"
    )

    recipient_frame.place(
        relx=0.50,
        rely=0.50,
        relwidth=0.45,
        relheight=0.23
    )

    recipient_widgets = {
        "drop": None,
        "records": None,
        "assoc": None,
        "assoc_records": None
    }


    def change_recipient(event):

        driver.clear_frame(recipient_frame)

        choice = recipient_type.get()

        if choice == "Actor":

            actor_text = tk.Label(
                recipient_frame,
                text="Recipient Actor",
                background="#f7eed5",
                foreground="#c7b332",
                font=("Futura", 18, 'bold')
            )

            actor_text.place(relx=0.0, rely=0.0)

            actor_drop = ttk.Combobox(
                recipient_frame,
                values=actors,
                state='readonly'
            )

            actor_drop.place(
                relx=0.0,
                rely=0.25,
                relwidth=0.85
            )

            assoc_text = tk.Label(
                recipient_frame,
                text="Associated Movie",
                background="#f7eed5",
                foreground="#c7b332",
                font=("Futura", 18, 'bold')
            )

            assoc_text.place(relx=0.0, rely=0.50)

            assoc_drop = ttk.Combobox(
                recipient_frame,
                values=movies,
                state='readonly'
            )

            assoc_drop.place(
                relx=0.0,
                rely=0.75,
                relwidth=0.85
            )

            recipient_widgets["drop"] = actor_drop
            recipient_widgets["records"] = actor_records
            recipient_widgets["assoc"] = assoc_drop
            recipient_widgets["assoc_records"] = movie_records

        elif choice == "Movie":

            movie_text = tk.Label(
                recipient_frame,
                text="Recipient Movie",
                background="#f7eed5",
                foreground="#c7b332",
                font=("Futura", 18, 'bold')
            )

            movie_text.place(relx=0.0, rely=0.0)

            movie_drop = ttk.Combobox(
                recipient_frame,
                values=movies,
                state='readonly'
            )

            movie_drop.place(
                relx=0.0,
                rely=0.25,
                relwidth=0.85
            )

            recipient_widgets["drop"] = movie_drop
            recipient_widgets["records"] = movie_records
            recipient_widgets["assoc"] = None
            recipient_widgets["assoc_records"] = None


    recipient_type.bind(
        "<<ComboboxSelected>>",
        change_recipient
    )


    def add_record_connect():

        actorID = None
        recipientMovieID = None
        associatedMovieID = None

        if recipient_type.get() == "Actor":

            actorID = selected_id(
                recipient_widgets["drop"],
                recipient_widgets["records"]
            )

            if recipient_widgets["assoc"] is not None:

                associatedMovieID = selected_id(
                    recipient_widgets["assoc"],
                    recipient_widgets["assoc_records"]
                )

        elif recipient_type.get() == "Movie":

            recipientMovieID = selected_id(
                recipient_widgets["drop"],
                recipient_widgets["records"]
            )

        if not a.add_award(
            category,
            type_drop,
            organization,
            year,
            actorID,
            recipientMovieID,
            associatedMovieID
        ):
            return

        category.delete(0, tk.END)
        type_drop.set('')
        organization.delete(0, tk.END)
        year.delete(0, tk.END)
        recipient_type.set('')

        driver.clear_frame(recipient_frame)

        messagebox.showinfo(
            message="Successfully added Award Record"
        )

    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 30, 'bold'),
        command=lambda: awards_main_menu(frame)
    )

    add = tk.Button(
        frame,
        text="Add Record",
        font=("Futura", 30, 'bold'),
        command=add_record_connect
    )

    back.place(
        relx=0.25,
        rely=0.90,
        anchor="center",
        relwidth=0.40,
        height=75
    )

    add.place(
        relx=0.76,
        rely=0.90,
        anchor="center",
        relwidth=0.39,
        height=75
    )

# ==================================================
# UPDATE AWARD
# ==================================================

def awards_update_menu(frame):

    driver.clear_frame(frame)

    records, display = a.get_awards()

    title = tk.Label(
        frame,
        text="Award Records - Update",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 50, 'bold')
    )

    title.place(relx=0.5, rely=0.08, anchor="center")

    select_lbl = tk.Label(
        frame,
        text="Award Record",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    select_lbl.place(relx=0.07, rely=0.18)

    awards_box = ttk.Combobox(
        frame,
        values=display,
        state='readonly'
    )

    awards_box.place(
        relx=0.07,
        rely=0.26,
        relwidth=0.35
    )

    attributes = tk.Listbox(
        frame,
        font=("Courier", 11)
    )

    attributes.place(
        relx=0.55,
        rely=0.18,
        relwidth=0.35,
        relheight=0.35
    )

    def load_attributes(event):

        idx = awards_box.current()

        if idx == -1:
            return

        awardID = records[idx][0]

        show_attributes(
            attributes,
            awardID
        )

    awards_box.bind(
        "<<ComboboxSelected>>",
        load_attributes
    )

    info = tk.Label(
        frame,
        text="Leave fields blank to retain current values",
        background="#f7eed5",
        foreground="#7a7a78",
        font=("Futura", 16, 'italic')
    )

    info.place(relx=0.07, rely=0.42)

    category = tk.Entry(frame)
    category.place(relx=0.07, rely=0.50, relwidth=0.20)

    type_drop = ttk.Combobox(
        frame,
        values=award_types,
        state='readonly'
    )

    type_drop.place(
        relx=0.30,
        rely=0.50,
        relwidth=0.20
    )

    organization = tk.Entry(frame)

    organization.place(
        relx=0.53,
        rely=0.50,
        relwidth=0.20
    )

    year = tk.Entry(frame)

    year.place(
        relx=0.76,
        rely=0.50,
        relwidth=0.15
    )

    def update_connect():

        index = awards_box.current()

        if index == -1:

            messagebox.showerror(
                title="Missing Selection",
                message="Please select an Award Record"
            )

            return

        awardID = records[index][0]
        
        if year.get().strip():

            if not a.is_year(
                year.get().strip()
            ):

                messagebox.showerror(
                    title="Invalid Year",
                    message="Please enter a valid year"
                )

                return
        
        if a.update_award(
            awardID,
            category,
            type_drop,
            organization,
            year,
            None,
            None,
            None
        ):

            messagebox.showinfo(
                message="Award Record Updated"
            )

            awards_main_menu(frame)

    update_btn = tk.Button(
        frame,
        text="Update",
        font=("Futura", 25, 'bold'),
        command=update_connect
    )

    update_btn.place(
        relx=0.74,
        rely=0.86,
        anchor="center",
        relwidth=0.30,
        height=60
    )

    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 25, 'bold'),
        command=lambda: awards_main_menu(frame)
    )

    back.place(
        relx=0.25,
        rely=0.86,
        anchor="center",
        relwidth=0.30,
        height=60
    )


# ==================================================
# DELETE AWARD
# ==================================================

def awards_delete_menu(frame):

    driver.clear_frame(frame)

    records, display = a.get_awards()

    title = tk.Label(
        frame,
        text="Award Records - Delete",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 50, 'bold')
    )

    title.place(relx=0.5, rely=0.08, anchor="center")

    box = ttk.Combobox(
        frame,
        values=display,
        state='readonly'
    )

    box.place(
        relx=0.08,
        rely=0.25,
        relwidth=0.35
    )

    attrs = tk.Listbox(
        frame,
        font=("Courier", 11)
    )

    attrs.place(
        relx=0.55,
        rely=0.20,
        relwidth=0.35,
        relheight=0.45
    )

    def load_attributes(event):

        idx = box.current()

        if idx == -1:
            return

        awardID = records[idx][0]

        show_attributes(
            attrs,
            awardID
        )

    box.bind(
        "<<ComboboxSelected>>",
        load_attributes
    )

    def delete_connect():

        idx = box.current()

        if idx == -1:

            messagebox.showerror(
                title="Missing Selection",
                message="Please select an Award Record"
            )

            return

        awardID = records[idx][0]

        confirm = messagebox.askyesno(
            title="Delete Award",
            message="Are you sure?"
        )

        if not confirm:
            return

        a.delete_award(awardID)

        messagebox.showinfo(
            message="Award Record Deleted"
        )

        awards_delete_menu(frame)

    delete_btn = tk.Button(
        frame,
        text="Delete",
        font=("Futura", 25, 'bold'),
        command=delete_connect
    )

    delete_btn.place(
        relx=0.74,
        rely=0.86,
        anchor="center",
        relwidth=0.30,
        height=60
    )

    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 25, 'bold'),
        command=lambda: awards_main_menu(frame)
    )

    back.place(
        relx=0.25,
        rely=0.86,
        anchor="center",
        relwidth=0.30,
        height=60
    )


# ==================================================
# VIEW RECORDS
# ==================================================

def awards_view_menu(frame):

    driver.clear_frame(frame)

    ids = [
        record[0]
        for record in a.get_ids()
    ]

    categories = a.get_categories()
    types = a.get_types()
    organizations = a.get_organizations()
    years = a.get_years()

    title = tk.Label(
        frame,
        text="Award Records - View",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 50, 'bold')
    )

    title.place(
        relx=0.5,
        rely=0.08,
        anchor="center"
    )

    # =========================
    # FILTERS
    # =========================

    filter_text = tk.Label(
        frame,
        text="Filter By",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 18, 'bold')
    )

    filter_text.place(
        relx=0.05,
        rely=0.15
    )

    filter_drop = ttk.Combobox(
        frame,
        values=[
            "AwardID",
            "AwardCategory",
            "AwardType",
            "Organization",
            "Year"
        ],
        state='readonly'
    )

    filter_drop.place(
        relx=0.05,
        rely=0.20,
        relwidth=0.18
    )

    value_drop = ttk.Combobox(
        frame,
        state='readonly'
    )

    value_drop.place(
        relx=0.25,
        rely=0.20,
        relwidth=0.25
    )

    def update_values(event):

        option = filter_drop.get()

        if option == "AwardID":

            value_drop.configure(
                values=ids
            )

        elif option == "AwardCategory":

            value_drop.configure(
                values=categories
            )

        elif option == "AwardType":

            value_drop.configure(
                values=types
            )

        elif option == "Organization":

            value_drop.configure(
                values=organizations
            )

        elif option == "Year":

            value_drop.configure(
                values=years
            )

        value_drop.set("")

    filter_drop.bind(
        "<<ComboboxSelected>>",
        update_values
    )

    # =========================
    # TABLE
    # =========================

    columns = (
        "AwardID",
        "Category",
        "Type",
        "Organization",
        "Year",
        "ActorID",
        "MovieID",
        "AssociatedMovieID"
    )

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show='headings'
    )

    for col in columns:

        tree.heading(
            col,
            text=col
        )

        tree.column(
            col,
            width=120
        )

    tree.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(120, 20)
    )

    # =========================
    # LOAD ALL RECORDS
    # =========================

    records = a.view_award(
        "",
        ""
    )

    if records:

        for row in records:

            tree.insert(
                '',
                tk.END,
                values=row
            )

    # =========================
    # FILTER FUNCTION
    # =========================

    def filter_records():

        records = a.view_award(
            filter_drop.get(),
            value_drop.get()
        )

        if records is False:
            return

        tree.delete(
            *tree.get_children()
        )

        for row in records:

            tree.insert(
                '',
                tk.END,
                values=row
            )

    # =========================
    # BUTTON FRAME
    # =========================

    controls = tk.Frame(
        frame,
        bg="#f7eed5"
    )

    controls.pack(
        fill='x'
    )

    refresh = tk.Button(
        controls,
        text="Refresh",
        font=("Futura", 18, 'bold'),
        command=lambda:
            refresh_records(tree)
    )

    refresh.pack(
        side='left',
        padx=10,
        pady=10
    )

    filter_btn = tk.Button(
        controls,
        text="Filter",
        font=("Futura", 18, 'bold'),
        command=filter_records
    )

    filter_btn.pack(
        side='left',
        padx=10,
        pady=10
    )

    back = tk.Button(
        controls,
        text="Back",
        font=("Futura", 18, 'bold'),
        command=lambda:
            awards_main_menu(frame)
    )

    back.pack(
        side='right',
        padx=10,
        pady=10
    )


def refresh_records(tree):

    for row in tree.get_children():
        tree.delete(row)

    result = a.view_award("", "")

    if result:

        for record in result:

            tree.insert(
                '',
                tk.END,
                values=record
            )