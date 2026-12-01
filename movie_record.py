from tkinter import messagebox

import movie_logic as ml
import tkinter as tk
from tkinter import ttk
import driver as driver
import main_menu as m

def show_attr(listbox, movieID):
    listbox.delete(0, tk.END)

    movieID, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre = ml.get_attr(movieID)

    listbox.insert(tk.END, f"ID: {movieID}", f"Title: {title}", f"Release Date: {relDate}", f"Production Studio: {prodStudio}", f"Budget: {budget}", f"Earnings: {earnings}", f"Age Rating: {ageRating}", f"Runtime: {runtime}", f"Genre: {genre}")

def movie_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Movie Records", background="#f7eed5", font=("Futura", 75, 'bold'), foreground="#c7b332")
    search = tk.Button(frame, text="Search Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_search_menu(frame=frame))
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_add_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_update_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_delete_menu(frame=frame))
    view = tk.Button(frame, text="View Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_view_menu(frame=frame))
    back = tk.Button(frame, text="Back to Main Menu", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: m.main_menu(frame=frame))

    text.place(relx=0.5, rely=0.13, anchor="center")
    add.place(relx=0.26, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    update.place(relx=0.74, rely=0.38, anchor="center", relwidth=0.45, relheight=0.2)
    delete.place(relx=0.26, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    view.place(relx=0.74, rely=0.62, anchor="center", relwidth=0.45, relheight=0.2)
    back.place(relx=0.5, rely=0.86, anchor="center", relwidth=0.93, relheight=0.2)

def movie_search_menu(frame):
    driver.clear_frame(frame)
    text = tk.Label(frame, text="Movie Records - Search", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.10, anchor="center")

    text_id = tk.Label(frame, text="Search by ID",background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_id.place(relx=0.08, rely=0.20)
    id = tk.Entry(frame, font=("Futura", 25, 'bold'))
    id.place(relx=0.083, rely=0.27, relwidth=.39, height=50)

    table_frame = tk.Frame(frame)
    table_frame.place(relx=0.5, rely=0.58, anchor="center", relwidth=0.84, relheight=0.38)

    records = ttk.Treeview(table_frame, columns=('id', 'title', 'reldate', 'prodstudio', 'budget', 'earnings', 'age', 'runtime', 'genre'), show='headings')
    records.heading('id', text="MovieID")
    records.heading('title', text="Title")
    records.heading('reldate', text="Release Date")
    records.heading('prodstudio', text="Production Studio")
    records.heading('budget', text="Budget")
    records.heading('earnings', text="Earnings")
    records.heading('age', text="Age Rating")
    records.heading('runtime', text="Runtime (in Minutes)")
    records.heading('genre', text="Genre")
    
    records.configure(displaycolumns=('id','title', 'reldate', 'prodstudio', 'budget', 'earnings', 'age', 'runtime', 'genre'))
    records.place(relx=0, rely=0, relwidth=1, relheight=1)

    def movie_search(id):
        for row in records.get_children(): #clears searches 
            records.delete(row)

        mId=id.get().strip()
        if not mId.isdigit():
            tk.messagebox.showerror("Error", "Please enter a valid ID")
            return

        movie = ml.get_movie(int(mId))

        if movie:
            records.insert("", tk.END, values=movie)
        else:
            tk.messagebox.showerror("Error", "Invalid ID")

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_menu(frame=frame))
    search = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_search(id))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    search.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def movie_add_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Movie Records - Add", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.10, anchor="center")

    # Dropdowns that dynamically update
    studios = ml.populate_studios()
    genres = ml.populate_genres()

    def movie_add_record(title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
        if ml.add_movie(title.get(), relDate.get(), prodStudio.get(), budget.get(), earnings.get(), ageRating.get(), runtime.get(), genre.get()):
            tk.messagebox.showinfo("Success", "Movie record added successfully.")
        else:
            return

        nonlocal studios, genres

        title.delete(0, tk.END)
        relDate.delete(0, tk.END)
        prodStudio.delete(0, tk.END)
        budget.delete(0, tk.END)
        earnings.delete(0, tk.END)
        ageRating.set('')
        runtime.delete(0, tk.END)
        genre.delete(0, tk.END)

        studios = ml.populate_studios()
        genres = ml.populate_genres()

        studioDrop['values'] = studios
        genreDrop['values'] = genres

    #left side of the screen
    # title entry field layout
    text_title = tk.Label(frame, text="Title of Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_title.place(relx=0.08, rely=0.20)
    title = tk.Entry(frame, font=("Futura", 25, 'bold'))
    title.place(relx=0.083, rely=0.27, relwidth=.39, height=50)

    # Release Date field layout
    text_relDate = tk.Label(frame, text="Release Date (YYYY-MM-DD)", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_relDate.place(relx=0.08, rely=0.35)
    relDate = tk.Entry(frame, font=("Futura", 25, 'bold'))
    relDate.place(relx=0.083, rely=0.42, relwidth=.39, height=50)

    # Prod Studio field layout
    text_prodStudio = tk.Label(frame, text="Production Studio", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_prodStudio.place(relx=0.08, rely=0.49)
    studioDrop = ttk.Combobox(frame, values=studios, font=("Futura", 25, 'bold'))
    studioDrop.place(relx=0.083, rely=0.56, relwidth=.39, height=50)

    # Budget field layout
    text_budget = tk.Label(frame, text="Budget", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_budget.place(relx=0.08, rely=0.63)
    budget = tk.Entry(frame, font=("Futura", 25, 'bold'))
    budget.place(relx=0.083, rely=0.7, relwidth=.39, height=50)

    #right side 
    #runtime field layout
    text_runtime = tk.Label(frame, text="Runtime (in minutes)", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_runtime.place(relx=0.53, rely=0.2)
    runtime = tk.Entry(frame, font=("Futura", 25, 'bold'))
    runtime.place(relx=0.533, rely=0.27, relwidth=.39, height=50)

    # age_rating field layout
    age_ratings = ["G", "PG", "PG-13", "R", "NC-17"]
    text_age_rating = tk.Label(frame, text="Age Rating", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_age_rating.place(relx=0.53, rely=0.35)
    age_rating_drop = ttk.Combobox(frame, values=age_ratings, font=("Futura", 30, 'bold'), state='readonly')
    age_rating_drop.place(relx=0.533, rely=0.42, relwidth=.39, height=50)

    #genre field layout
    text_genre = tk.Label(frame, text="Genre", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_genre.place(relx=0.53, rely=0.49)
    genreDrop = ttk.Combobox(frame, values=genres, font=("Futura", 25, 'bold'))
    genreDrop.place(relx=0.533, rely=0.56, relwidth=.39, height=50)

    # Earnings field layout
    text_earnings = tk.Label(frame, text="Earnings", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_earnings.place(relx=0.53, rely=0.63)
    earnings = tk.Entry(frame, font=("Futura", 25, 'bold'))
    earnings.place(relx=0.533, rely=0.7, relwidth=.39, height=50)

    # Buttons
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_menu(frame=frame))
    add = tk.Button(frame, text="Add Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_add_record(title, relDate, studioDrop, budget, earnings, age_rating_drop, runtime, genreDrop))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    add.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)


def movie_update_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Movie Records - Update", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    #id dorp down
    records, movies= ml.get_movies()
    studios = ml.populate_studios() # Prod Studios dropdown
    genres = ml.populate_genres() # Genres dropdown
    updId = None

    def on_select(event):
        index = movie_id_drop.current()
        movieId = records[index][0]
        nonlocal updId
        updId = movieId
        show_attr(attributes, movieId)

    def update_record(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre, listbox):
        if not updId:
            tk.messagebox.showerror("Error", "Please select a movie to update.")
            return

        if not ml.update_movie(updId, title.get(), relDate.get(), prodStudio.get(), budget.get(), earnings.get(), ageRating.get(), runtime.get(), genre.get()):
            return

        nonlocal records, movies, studios, genres

        title.delete(0, tk.END)
        relDate.delete(0, tk.END)
        prodStudio.set('')
        budget.delete(0, tk.END)
        earnings.delete(0, tk.END)
        ageRating.set('')
        runtime.delete(0, tk.END)
        genre.set('')
        listbox.delete(0, tk.END)

        records, movies = ml.get_movies()
        studios = ml.populate_studios()
        genres = ml.populate_genres()
        
        studioDrop['values'] = studios
        genreDrop['values'] = genres

        movie_id_drop['values'] = movies
        movie_id_drop.set('')

        tk.messagebox.showinfo("Success", "Movie record updated successfully.")

    text_movieId = tk.Label(frame, text="Choose a Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_movieId.place(relx=0.07, rely=0.2)
    movie_id_drop = ttk.Combobox(frame, values=movies, font=("Futura", 23, 'bold'), state='readonly')
    movie_id_drop.bind("<<ComboboxSelected>>", on_select)
    movie_id_drop.place(relx=0.07, rely=0.27, relwidth=0.3)

    text_attributes = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_attributes.place(relx=0.07, rely=0.35)
    attributes = tk.Listbox(frame, font=("Futura", 15, 'bold'))
    attributes.place(relx=0.07, rely=0.42, relwidth=0.325, relheight=0.38)

    text_title = tk.Label(frame, text="Title of Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_title.place(relx=0.42, rely=0.22)
    title = tk.Entry(frame, font=("Futura", 20, 'bold'))
    title.place(relx=0.424, rely=0.27, relwidth=.235, height=35)

    text_relDate = tk.Label(frame, text="Release Date (YYYY-MM-DD)", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_relDate.place(relx=0.42, rely=0.35)
    relDate = tk.Entry(frame, font=("Futura", 20, 'bold'))
    relDate.place(relx=0.424, rely=0.4, relwidth=.235, height=35)

    text_prodStudio = tk.Label(frame, text="Production Studio", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_prodStudio.place(relx=0.42, rely=0.49)
    studioDrop = ttk.Combobox(frame, values=studios, font=("Futura", 20, 'bold'))
    studioDrop.place(relx=0.424, rely=0.54, relwidth=.235, height=35)

    text_budget = tk.Label(frame, text="Budget", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_budget.place(relx=0.42, rely=0.63)
    budget = tk.Entry(frame, font=("Futura", 20, 'bold'))
    budget.place(relx=0.424, rely=0.68, relwidth=.235, height=35)

    text_earnings = tk.Label(frame, text="Earnings", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_earnings.place(relx=0.7, rely=0.63)
    earnings = tk.Entry(frame, font=("Futura", 20, 'bold'))
    earnings.place(relx=0.704, rely=0.68, relwidth=.235, height=35)

    age_ratings = ["G", "PG", "PG-13", "R", "NC-17"]
    text_ageRating = tk.Label(frame, text="Age Rating", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_ageRating.place(relx=0.7, rely=0.35)
    ageRating = ttk.Combobox(frame, values=age_ratings, font=("Futura", 20, 'bold'), state='readonly')
    ageRating.set('')
    ageRating.place(relx=0.704, rely=0.4, relwidth=.235, height=35)

    text_runtime = tk.Label(frame, text="Runtime (in minutes)", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_runtime.place(relx=0.7, rely=0.22)
    runtime = tk.Entry(frame, font=("Futura", 20, 'bold'))
    runtime.place(relx=0.704, rely=0.27, relwidth=.235, height=35)

    text_genre = tk.Label(frame, text="Genre", background="#f7eed5", foreground="#c7b332", font=("Futura", 21, 'bold'))
    text_genre.place(relx=0.7, rely=0.49)
    genreDrop = ttk.Combobox(frame, values=genres, font=("Futura", 20, 'bold'))
    genreDrop.place(relx=0.704, rely=0.54, relwidth=.235, height=35)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_menu(frame=frame))
    update = tk.Button(frame, text="Update Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: update_record(updId, title, relDate, studioDrop, budget, earnings, ageRating, runtime, genreDrop, attributes))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    update.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def movie_delete_menu(frame):
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Movie Records - Delete", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    records, movies = ml.get_movies()
    delId = None

    def on_select(event):
        index = movie_id_drop.current()
        movieId = records[index][0]
        nonlocal delId
        delId = movieId
        show_attr(attributes, movieId)

    def delete_record(movieId):
        nonlocal delId
        if not ml.delete_movie(delId):
            return

        attributes.delete(0, tk.END)
        nonlocal records, movies
        records, movies = ml.get_movies()

        delId = None
        movie_id_drop['values'] = movies
        movie_id_drop.set('')

        messagebox.showinfo("Success", "Movie record deleted successfully.")

    text_movieId = tk.Label(frame, text="Choose a Movie", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_movieId.place(relx=0.07, rely=0.2)
    movie_id_drop = ttk.Combobox(frame, values=movies, font=("Futura", 30, 'bold'), state='readonly')
    movie_id_drop.bind("<<ComboboxSelected>>", on_select)
    movie_id_drop.place(relx=0.07, rely=0.27, relwidth=0.4)

    text_attributes = tk.Label(frame, text="Current Attributes", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_attributes.place(relx=0.53, rely=0.2)
    attributes = tk.Listbox(frame, font=("Futura", 20, 'bold'))
    attributes.place(relx=0.53, rely=0.27, relwidth=0.4, relheight=0.47)

    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: movie_menu(frame=frame))
    delete = tk.Button(frame, text="Delete Record", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda: delete_record(delId))
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    delete.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)
        

def movie_view_menu(frame): #filter
    driver.clear_frame(frame)

    text = tk.Label(frame, text="Movie Records - View", background="#f7eed5", font=("Futura", 50, 'bold'), foreground="#c7b332")
    text.place(relx=0.5, rely=0.13, anchor="center")

    filters = ["MovieID", "Production Studio", "Age Rating", "Genre", "Budget to Earnings Ratio"]
    filter_field = None

    def select_filter(event):
        filter_choice = filter_drop.get()
        filter_view(filter_choice)

    def filter_view(filter):  #no return type becuase it modifies filter_field variaBble
        driver.clear_frame(filter_frame)
        nonlocal filter_field

        if(filter == "MovieID"):
            ids = ml.populate_ids()
            text_id = tk.Label(filter_frame, text="Movie ID", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_id.place(relx=0.06, rely=0.1)
            id_drop = ttk.Combobox(filter_frame, values=ids, font=("Futura", 13, 'bold'), state='readonly')
            id_drop.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)
        
            filter_field = id_drop

        elif(filter == "Production Studio"):
            studios = ml.populate_studios()
            text_prodStudio = tk.Label(filter_frame, text="Production Studio", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_prodStudio.place(relx=0.06, rely=0.1)
            prodStudio = ttk.Combobox(filter_frame, values=studios, font=("Futura", 13, 'bold'))
            prodStudio.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field = prodStudio

        elif(filter == "Age Rating"):
            ratings = ["G", "PG", "PG-13", "R", "NC-17"]
            text_rating = tk.Label(filter_frame, text="Age Rating",  background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_rating.place(relx=0.06, rely=0.1)
            rating_drop = ttk.Combobox(filter_frame, values=ratings, font=("Futura", 13, 'bold'), state='readonly')
            rating_drop.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field = rating_drop

        elif(filter == "Genre"):
            genres = ml.populate_genres()
            text_genre = tk.Label(filter_frame, text="Genre", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_genre.place(relx=0.06, rely=0.1)
            genre = ttk.Combobox(filter_frame, values=genres, font=("Futura",13,'bold'))
            genre.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field = genre

        elif(filter == "Budget to Earnings Ratio"):
            text_ratio = tk.Label(filter_frame, text="Budget to Earnings Ratio", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
            text_ratio.place(relx=0.06, rely=0.1)
            ratio = tk.Entry(filter_frame, font=("Futura", 13, 'bold'))
            ratio.place(relx=0.063, rely=0.27, relwidth=0.50, height=30)

            filter_field = ratio

    def view_action(): 
        if filter_field is None:
            view_record_connect(records, filter_drop.get())
        else:
            condition = filter_field.get().strip()
            view_record_connect(records, filter_drop.get(), condition)

    def clear_action(): #when clear button is clicked
        nonlocal filter_field
        filter_field = None
        remove_filter(filter_frame, filter_drop)

    text_filter = tk.Label(frame, text="Choose a Filter", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_filter.place(relx=0.03,rely=0.2)
    filter_drop = ttk.Combobox(frame, values=filters, font=("Futura",13,'bold'), state='readonly')
    filter_drop.set('')
    filter_drop.bind("<<ComboboxSelected>>", select_filter)
    filter_drop.place(relx=0.03, rely=0.27, relwidth=0.24, height=30)

    filter_frame = tk.Frame(frame, background="#f7eed5")
    filter_frame.place(relx=0.0, rely=0.33, relwidth=0.5, relheight=0.4)

    text_records = tk.Label(frame, text="Records", background="#f7eed5", foreground="#c7b332", font=("Futura", 30, 'bold'))
    text_records.place(relx=0.59, rely=0.2)

    table_frame = tk.Frame(frame, background="black")
    table_frame.place(relx=0.34, rely=0.27, relwidth=0.63, relheight=0.5)

    records = ttk.Treeview(table_frame, columns=('id', 'title', 'reldate', 'prodstudio', 'budget', 'earnings', 'age', 'runtime', 'genre', 'performance'), show='headings')
    records.heading('id', text="MovieID")
    records.heading('title', text="Title")
    records.heading('reldate', text="Release Date")
    records.heading('prodstudio', text="Production Studio")
    records.heading('budget', text="Budget")
    records.heading('earnings', text="Earnings")
    records.heading('age', text="Age Rating")
    records.heading('runtime', text="Runtime (in Minutes)")
    records.heading('genre', text="Genre")
    records.heading('performance', text="Budget to Earnings Ratio")

    records.configure(displaycolumns=('id','title', 'reldate', 'prodstudio', 'budget', 'earnings', 'age', 'runtime', 'genre')) 
    records.column('id', width=60, stretch=False)  
    records.column('title', width=180, stretch=False)
    records.column('reldate', width=100, stretch=False)  
    records.column('prodstudio', width=170, stretch=False)  
    records.column('budget', width=100, stretch=False) 
    records.column('earnings', width=110, stretch=False) 
    records.column('age', width=90, stretch=False) 
    records.column('runtime', width=140, stretch=False)  
    records.column('genre', width=100, stretch=False)  
    records.column('performance', width=150, stretch=False) 
    records.place(relx=0, rely=0, relwidth=1, relheight=1, width=-18, height=-18)    

    x_scroll= ttk.Scrollbar(table_frame, orient="horizontal", command=records.xview)
    x_scroll.pack(side="bottom", fill="x")
    y_scroll= ttk.Scrollbar(table_frame, orient="vertical", command=records.yview)
    y_scroll.pack(side="right", fill="y")
    records.configure(xscrollcommand=x_scroll.set, yscrollcommand=y_scroll.set) 

    clear = tk.Button(frame, text="Clear Filter", font=("Futura", 15, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=clear_action)
    back = tk.Button(frame, text="Back", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=lambda:movie_menu(frame=frame))
    view = tk.Button(frame, text="View", font=("Futura", 30, 'bold'), fg='#7a7a78', activeforeground='#d1c92a', command=view_action)
    clear.place(relx=0.15, rely=0.73, anchor="center", relwidth=0.13, height=38)
    back.place(relx=0.25, rely=0.9, anchor="center", relwidth=0.40, height=75)
    view.place(relx=0.76, rely=0.9, anchor="center", relwidth=0.39, height=75)

def remove_filter(filter_frame, drop_down):
    driver.clear_frame(filter_frame)
    drop_down.set('')

def view_record_connect(table, filter_val, condition=None):
    if filter_val == "Budget to Earnings Ratio":  
        table.configure(displaycolumns=('id', 'title', 'budget', 'earnings', 'performance')) 
    else:  
        table.configure(displaycolumns=('id', 'title', 'reldate', 'prodstudio', 'budget', 'earnings', 'age', 'runtime', 'genre'))  
    table.xview_moveto(0) 
    records = ml.view_movie(filter_val, condition)

    if type(records) == list and not records:
        table.delete(*table.get_children())
        return
    elif not records:
        return

    table.delete(*table.get_children())

    if filter_val == '':
        for i in range(len(records)):
            idx =table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'title', records[i][1])
            table.set(idx, 'reldate', records [i][2])
            table.set(idx, 'prodstudio', records[i][3])
            table.set(idx, 'budget', records [i][4])
            table.set(idx, 'earnings', records[i][5])
            table.set(idx, 'age', records [i][6])
            table.set(idx, 'runtime', records [i][7])
            table.set(idx, 'genre', records [i][8])

    elif filter_val == "MovieID":
        idx = table.insert('', tk.END)
        table.set(idx, 'id', records[0][0])
        table.set(idx, 'title', records[0][1])
        table.set(idx, 'reldate', records[0][2])
        table.set(idx, 'prodstudio', records[0][3])
        table.set(idx, 'budget', records[0][4])
        table.set(idx, 'earnings', records[0][5])
        table.set(idx, 'age', records [0][6])
        table.set(idx, 'runtime', records [0][7])
        table.set(idx, 'genre', records [0][8])
    
    elif filter_val == "Production Studio":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'title', records[i][1])
            table.set(idx, 'reldate', records [i][2])
            table.set(idx, 'prodstudio', records[i][3])
            table.set(idx, 'budget', records [i][4])
            table.set(idx, 'earnings', records[i][5])
            table.set(idx, 'age', records [i][6])
            table.set(idx, 'runtime', records [i][7])
            table.set(idx, 'genre', records [i][8])

    elif filter_val == "Age Rating":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'title', records[i][1])
            table.set(idx, 'reldate', records [i][2])
            table.set(idx, 'prodstudio', records[i][3])
            table.set(idx, 'budget', records [i][4])
            table.set(idx, 'earnings', records[i][5])
            table.set(idx, 'age', records [i][6])
            table.set(idx, 'runtime', records [i][7])
            table.set(idx, 'genre', records [i][8])

    elif filter_val == "Genre":
        for i in range(len(records)):
            idx = table.insert('', tk.END)

            table.set(idx, 'id', records[i][0])
            table.set(idx, 'title', records[i][1])
            table.set(idx, 'reldate', records [i][2])
            table.set(idx, 'prodstudio', records[i][3])
            table.set(idx, 'budget', records [i][4])
            table.set(idx, 'earnings', records[i][5])
            table.set(idx, 'age', records [i][6])
            table.set(idx, 'runtime', records [i][7])
            table.set(idx, 'genre', records [i][8])

    elif filter_val == "Budget to Earnings Ratio":
        for i in range(len(records)):
            idx = table.insert('', tk.END)
        
            table.set(idx, 'id', records[i][0])
            table.set(idx, 'title', records[i][1])
            table.set(idx, 'reldate', records [i][2])
            table.set(idx, 'prodstudio', records[i][3])
            table.set(idx, 'budget', records [i][4])
            table.set(idx, 'earnings', records[i][5])
            table.set(idx, 'age', records [i][6])
            table.set(idx, 'runtime', records [i][7])
            table.set(idx, 'genre', records [i][8])
        
        # gets thje performance ratio and deisplays the column
            if records[i][4] is not None and records[i][4] != 0 and records[i][5] is not None:
                ratio = records[i][5] / records[i][4]
                table.set(idx, 'performance', round(ratio, 2))
            else:
                table.set(idx, 'performance', 'N/A')
