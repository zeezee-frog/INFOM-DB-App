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

    # ==================================================
    # RECIPIENT TYPE (MUST BE CHOSEN FIRST)
    # ==================================================

    recipient_type_text = tk.Label(
        frame,
        text="Recipient Type",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 30, 'bold')
    )

    recipient_type_text.place(
        relx=0.07,
        rely=0.16
    )

    recipient_type = ttk.Combobox(
        frame,
        values=recipient_types,
        state='readonly',
        font=("Futura", 18, 'bold')
    )

    recipient_type.place(
        relx=0.07,
        rely=0.23,
        relwidth=0.37,
        height=40
    )

    # ==================================================
    # AWARD DETAILS
    # ==================================================

    category_text = tk.Label(
        frame,
        text="Award Category",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    category_text.place(
        relx=0.07,
        rely=0.58
    )

    category = tk.Entry(
        frame,
        font=("Futura", 18, 'bold'),
        state='disabled'
    )

    category.place(
        relx=0.07,
        rely=0.64,
        relwidth=0.37,
        height=40
    )

    type_text = tk.Label(
        frame,
        text="Award Type",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    type_text.place(
        relx=0.55,
        rely=0.58
    )

    type_drop = ttk.Combobox(
        frame,
        values=award_types,
        state='disabled',
        font=("Futura", 18, 'bold')
    )

    type_drop.place(
        relx=0.55,
        rely=0.64,
        relwidth=0.37,
        height=40
    )

    org_text = tk.Label(
        frame,
        text="Organization",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    org_text.place(
        relx=0.07,
        rely=0.73
    )

    organization = tk.Entry(
        frame,
        font=("Futura", 18, 'bold'),
        state='disabled'
    )

    organization.place(
        relx=0.07,
        rely=0.79,
        relwidth=0.37,
        height=40
    )

    year_text = tk.Label(
        frame,
        text="Year (YYYY)",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 25, 'bold')
    )

    year_text.place(
        relx=0.55,
        rely=0.73
    )

    year = tk.Entry(
        frame,
        font=("Futura", 18, 'bold'),
        state='disabled'
    )

    year.place(
        relx=0.55,
        rely=0.79,
        relwidth=0.37,
        height=40
    )

    recipient_frame = tk.Frame(
        frame,
        background="#f7eed5"
    )

    recipient_frame.place(
        relx=0.07,
        rely=0.31,
        relwidth=0.85,
        relheight=0.22
    )

    recipient_widgets = {
        "drop": None,
        "records": None,
        "assoc": None,
        "assoc_records": None
    }


    def change_recipient(event):

        category.config(state='normal')

        type_drop.config(state='readonly')

        organization.config(state='normal')

        year.config(state='normal')

        driver.clear_frame(recipient_frame)

        choice = recipient_type.get()

        if choice == "Actor":

            actor_text = tk.Label(
                recipient_frame,
                text="Recipient Actor",
                background="#f7eed5",
                foreground="#c7b332",
                font=("Futura", 25, 'bold')
            )

            actor_text.place(relx=0.1, rely=0.07)

            actor_drop = ttk.Combobox(
                recipient_frame,
                values=actors,
                font=("Futura", 18, 'bold'),
                state='readonly'
            )

            actor_drop.place(
                relx=0.1,
                rely=0.3,
                relwidth=0.835
            )

            assoc_text = tk.Label(
                recipient_frame,
                text="Associated Movie",
                background="#f7eed5",
                foreground="#c7b332",
                font=("Futura", 25, 'bold')
            )

            assoc_text.place(relx=0.1, rely=0.57)

            assoc_drop = ttk.Combobox(
                recipient_frame,
                values=movies,
                font=("Futura", 18, 'bold'),
                state='readonly'
            )

            assoc_drop.place(
                relx=0.1,
                rely=0.8,
                relwidth=0.835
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
                font=("Futura", 25, 'bold')
            )

            movie_text.place(relx=0.1, rely=0.07)

            movie_drop = ttk.Combobox(
                recipient_frame,
                values=movies,
                font=("Futura", 18, 'bold'),
                state='readonly'
            )

            movie_drop.place(
                relx=0.1,
                rely=0.3,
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
        
        category.config(state='disabled')

        type_drop.config(state='disabled')

        organization.config(state='disabled')

        year.config(state='disabled')

        messagebox.showinfo(
            message="Successfully added Award Record"
        )

    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78', activeforeground='#d1c92a',
        command=lambda: awards_main_menu(frame)
    )

    add = tk.Button(
        frame,
        text="Add Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78', activeforeground='#d1c92a',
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
        text="Choose an Award Record",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 30, 'bold')
    )

    select_lbl.place(relx=0.07, rely=0.18)

    awards_box = ttk.Combobox(
        frame,
        values=display,
        font=("Futura", 30, 'bold'),
        state='readonly'
    )

    awards_box.place(
        relx=0.07,
        rely=0.25,
        relwidth=0.35
    )

    attributes_text = tk.Label(
        frame,
        text="Current Attributes",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 30, 'bold')
    )

    attributes_text.place(relx=0.07, rely=0.335)
    
    attributes = tk.Listbox(
        frame,
        font=("Courier", 11)
    )

    attributes.place(
        relx=0.07,
        rely=0.395,
        relwidth=0.35,
        relheight=0.41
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

    category_lbl = tk.Label(
        frame,
        text="Award Category",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 18, 'bold')
    )
    
    category_lbl.place(
        relx=0.53,
        rely=0.18
    )

    category = tk.Entry(
        frame,  
        font=("Futura", 14, 'bold')
    )
    category.place(
        relx=0.53,
        rely=0.23,
        relwidth=0.18
    )

    type_lbl = tk.Label(
        frame,
        text="Award Type",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 18, 'bold')
    )
    type_lbl.place(
        relx=0.75,
        rely=0.18
    )

    type_drop = ttk.Combobox(
        frame,
        values=award_types,
        state='readonly',
        font=("Futura", 14, 'bold')
    )
    type_drop.place(
        relx=0.75,
        rely=0.23,
        relwidth=0.18
    )

    organization_lbl = tk.Label(
        frame,
        text="Organization",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 18, 'bold')
    )
    organization_lbl.place(
        relx=0.53,
        rely=0.38
    )

    organization = tk.Entry(
        frame,
        font=("Futura", 14, 'bold')
    )
    organization.place(
        relx=0.53,
        rely=0.43,
        relwidth=0.18
    )

    year_lbl = tk.Label(
        frame,
        text="Year",
        background="#f7eed5",
        foreground="#c7b332",
        font=("Futura", 18, 'bold')
    )
    year_lbl.place(
        relx=0.75,
        rely=0.38
    )

    year = tk.Entry(
        frame,
        font=("Futura", 14, 'bold')
    )
    year.place(
        relx=0.75,
        rely=0.43,
        relwidth=0.18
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
        text="Update Record",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78', activeforeground='#d1c92a',
        command=update_connect
    )

    update_btn.place(
        relx=0.76,
        rely=0.90,
        anchor="center",
        relwidth=0.39,
        height=75
    )

    
    """ DON'T ADJUST """
    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 30, 'bold'),
        fg='#7a7a78', activeforeground='#d1c92a',
        command=lambda: awards_main_menu(frame)
    )

    back.place(
        relx=0.25,
        rely=0.90,
        anchor="center",
        relwidth=0.40,
        height=75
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

    text_id = tk.Label(frame, text="Choose an Award Record", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.07, rely=0.2)
    
    box = ttk.Combobox(
        frame,
        values=display,
        font=("Futura", 30, 'bold'),
        state='readonly'
    )

    box.place(
        relx=0.07,
        rely=0.27,
        relwidth=0.4
    )

    text_features = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_features.place(relx=0.53, rely=0.2)
    
    attrs = tk.Listbox(
        frame,
        font=("Futura", 20, 'bold')
    )

    attrs.place(relx=0.53, rely=0.27, relwidth=0.403, relheight=0.47)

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
        text="Delete Record",
        font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a',
        command=delete_connect
    )

    delete_btn.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

    back = tk.Button(
        frame,
        text="Back",
        font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a',
        command=lambda: awards_main_menu(frame)
    )

    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)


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

    table_frame = tk.Frame(
        frame,
        bg="#f7eed5"
    )

    table_frame.place(
        relx=0.03,
        rely=0.30,
        relwidth=0.94,
        relheight=0.48
    )

    tree = ttk.Treeview(
        table_frame,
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

    tree.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )

    x_scroll = ttk.Scrollbar(
        table_frame,
        orient="horizontal",
        command=tree.xview
    )

    x_scroll.pack(
        side="bottom",
        fill="x"
    )

    y_scroll = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    y_scroll.pack(
        side="right",
        fill="y"
    )

    tree.configure(
        xscrollcommand=x_scroll.set,
        yscrollcommand=y_scroll.set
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

    controls.place(
        relx=0.03,
        rely=0.82,
        relwidth=0.94,
        relheight=0.10
    )

    refresh = tk.Button(
        controls,
        text="Refresh",
        font=("Futura", 18, 'bold'),
        command=lambda: refresh_records(tree)
    )

    filter_btn = tk.Button(
        controls,
        text="Filter",
        font=("Futura", 18, 'bold'),
        command=filter_records
    )

    back = tk.Button(
        controls,
        text="Back",
        font=("Futura", 18, 'bold'),
        command=lambda: awards_main_menu(frame)
    )

    refresh.place(
        relx=0.02,
        rely=0.10,
        relwidth=0.18,
        relheight=0.80
    )

    filter_btn.place(
        relx=0.23,
        rely=0.10,
        relwidth=0.18,
        relheight=0.80
    )

    back.place(
        relx=0.80,
        rely=0.10,
        relwidth=0.18,
        relheight=0.80
    )


def refresh_records(tree):

    tree.delete(*tree.get_children())

    result = a.view_award("", "")

    if result:

        for record in result:

            tree.insert(
                '',
                tk.END,
                values=record
            )