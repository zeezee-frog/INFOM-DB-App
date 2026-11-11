import movie_data as md
import driver as dr
import tkinter as tk
import re
from datetime import datetime

def generate_movie_id(): #movie ID based on the current num of movies in the db
    all_movies = md.get_all()
    if not all_movies:
        return 1
    else:
        max_id = max(movie['movieId'] for movie in all_movies)
        return max_id + 1

def valid_date(date):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date):
        return False
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def valid_rating(rating):
    valid_ratings = ["G", "PG", "PG-13", "R", "NC-17"]
    return rating in valid_ratings

def get_all_movies():
    return md.get_all()

def add_movie(title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
    #title not allowes to be empty. MovieID is calculated
    movieId = generate_movie_id()

    if not title.strip():
        tk.showerror("Input Error", "Title cannot be empty.")
        return False

    if not valid_date(relDate):
        tk.showerror("Input Error", "Invalid release date format. Please use YYYY-MM-DD.")
        return False

    # Validate age rating
    if ageRating.strip() and not valid_rating(ageRating):
        tk.showerror("Input Error", "Invalid age rating.")
        return False

    #validate that budget, earnings, runtime are numbers
    if budget.strip() and not budget.get().isdigit() or int(budget.get()) <= 0:
        tk.showerror("Input Error", "Budget must be a positive number.")
        return False

    if earnings.strip() and not earnings.get().isdigit() or int(earnings.get()) <= 0:
        tk.showerror("Input Error", "Earnings must be a positive number.")
        return False

    if runtime.strip() and not runtime.get().isdigit() or int(runtime.get()) <= 0:
        tk.showerror("Input Error", "Runtime must be a positive number.")
        return False

    #setting ndef values
    rd = None if not relDate.strip() else relDate.get()
    ps = None if not prodStudio.strip() else prodStudio.get()
    b = None if not budget.strip() else budget.get()
    e = None if not earnings.strip() else earnings.get()
    ar = None if not ageRating.strip() else ageRating.get()
    r = None if not runtime.strip() else runtime.get()
    g = None if not genre.strip() else genre.get()

    md.add_movie(movieId, title, rd, ps, b, e, ar, r, g)

    return True

def update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
    #validation
    if movieId is None:
        tk.showerror("Input Error", "Movie ID cannot be empty.")
        return False

    if not valid_date(relDate):
        tk.showerror("Input Error", "Invalid release date format. Please use YYYY-MM-DD.")
        return False

    if budget.strip() and not budget.get().isdigit() or int(budget.get()) <= 0:
        tk.showerror("Input Error", "Budget must be a positive number.")
        return False

    if earnings.strip() and not earnings.get().isdigit() or int(earnings.get()) <= 0:
        tk.showerror("Input Error", "Earnings must be a positive number.")
        return False

    if runtime.strip() and not runtime.get().isdigit() or int(runtime.get()) <= 0:
        tk.showerror("Input Error", "Runtime must be a positive number.")
        return False

    if ageRating.strip() and not valid_rating(ageRating):
            tk.showerror("Input Error", "Invalid age rating.")
            return False

    md.update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre)
    return True

def delete_movie(movieId):
    if movieId is None:
        tk.showerror("Input Error", "Movie ID cannot be empty.")
        return False
    
    md.delete_movie(movieId)
    return True

def view_movie(filter, condition):
    if filter == "":
        return md.get_all()
    elif filter == "Production Studio":
        if not condition.strip():
            tk.showerror("Input Error", "Production Studio cannot be empty.")
            return False
        return md.filter_by_prodStudio(condition) #condition is the prodStudio name
    elif filter == "Age Rating":
        if not condition.strip():
            tk.showerror("Input Error", "Age Rating cannot be empty.")
            return False
        return md.filter_by_ageRating(condition) #condition is the ageRating
    elif filter == "Genre":
        if not condition.strip():
            tk.showerror("Input Error", "Genre cannot be empty.")
            return False
        return md.filter_by_genre(condition) #condition is the genre
