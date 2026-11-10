import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD",""),
    database=os.getenv("DB_NAME","letterboxd")
)

mycursor = mydb.cursor()

#FUNCTIONS

def add_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):
    sql = "INSERT INTO Movies (MovieID, Title, ReleaseDate, ProductionStudio, Budget, Earnings, AgeRating, Runtime, Genre) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
    val = (movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre) #tuple
    mycursor.execute(sql, val)
    mydb.commit()

def update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime,genre):

    current = get_movie(movieId)
    if not current:
        return "Movie not found"

    curTitle,curRelDate, curProdStudio, curBudget, curEarnings, curAgeRating, curRuntime, curGenre = current
    
    sql = "UPDATE Movies SET Title = %s, ReleaseDate = %s, ProductionStudio = %s, Budget = %s, Earnings = %s, AgeRating = %s, Runtime = %s, Genre = %s WHERE MovieID = %s"

    updTitle = updTitle if not title.get().strip() else title.get()
    updRelDate = curRelDate if not relDate.get().strip() else relDate.get()
    updProdStudio = curProdStudio if not prodStudio.get().strip() else prodStudio.get()
    updBudget = curBudget if not budget.get().strip() else budget.get()
    updEarnings = curEarnings if not earnings.get().strip() else earnings.get()
    updAgeRating = curAgeRating if not ageRating.get().strip() else ageRating.get()
    updRuntime = curRuntime if not runtime.get().strip() else runtime.get()
    updGenre = curGenre if not genre.get().strip() else genre.get()

    val = (updTitle, updRelDate, updProdStudio, updBudget, updEarnings, updAgeRating, updRuntime, updGenre, movieId) #tuple
    mycursor.execute(sql, val)
    mydb.commit()

def delete_movie(movieId):
    sql = "DELETE FROM Movies WHERE MovieID = %s"
    val = (movieId,)
    mycursor.execute(sql, val)
    mydb.commit()

def get_movie(movieId):
    sql = "SELECT * FROM Movies WHERE MovieID = %s"
    val = (movieId,) #tuple
    mycursor.execute(sql, val)
    result = mycursor.fetchone()
    return result

def get_all():
    sql = "SELECT * FROM Movies"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    return result

#FILTERS

def filter_by_prodStudio(prodStudio):
    sql = "SELECT * FROM Movies WHERE ProductionStudio = %s"
    val = (prodStudio,) #tuple
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result

def filter_by_ageRating(ageRating):
    sql = "SELECT * FROM Movies WHERE AgeRating = %s"
    val = (ageRating,) #tuple
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result

def filter_by_genre(genre):
    sql = "SELECT * FROM Movies WHERE Genre = %s"
    val = (genre,) #tuple
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result

#budget-to-earnings ratio filter, usually indication of performance of the movie sales
def filter_by_performance(ratio):
    sql = "SELECT * FROM Movies WHERE (Earnings / Budget) >= %s"
    val = (ratio,)
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result