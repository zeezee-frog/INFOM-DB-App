import movie_data as md
import driver as dr

def get_all_movies():
    return md.get_all()

def add_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
    md.add_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre)

def update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
    md.update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre)

def delete_movie(movieId):
    md.delete_movie(movieId)

def get_movie(movieId):
    return md.get_movie(movieId)

def filter_by_prodStudio(prodStudio):
    return md.filter_by_prodStudio(prodStudio)

def filter_by_ageRating(ageRating):
    return md.filter_by_ageRating(ageRating)

def filter_by_genre(genre):
    return md.filter_by_genre(genre)