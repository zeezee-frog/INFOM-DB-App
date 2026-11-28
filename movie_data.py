import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD",""),
    database=os.getenv("DB_NAME","letterboxd"),
    autocommit=True
)

mycursor = mydb.cursor()

def get_count(): #gets the total count of movies
    mycursor.execute("SELECT COUNT(*) FROM Movies")
    result = mycursor.fetchone()[0]
    return result

def get_genres():
    mycursor.execute("SELECT DISTINCT TRIM(TRAILING '\\r' FROM Genre) AS Genre FROM Movies ORDER BY Genre")
    result = mycursor.fetchall()
    return [row[0] for row in result]

def get_studios():
    mycursor.execute("SELECT DISTINCT ProductionStudio FROM Movies ORDER BY ProductionStudio")
    result = mycursor.fetchall()
    return [row[0] for row in result]

def get_ids():
    mycursor.execute("SELECT MovieID FROM Movies")
    result = mycursor.fetchall()
    return result

#FUNCTIONS

def add_movie(title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre):     # Removed manually generated MovieID
    sql = "INSERT INTO Movies (Title, ReleaseDate, ProductionStudio, Budget, Earnings, AgeRating, Runtime, Genre) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
    val = (title, relDate, prodStudio, budget, earnings, ageRating, runtime, genre) #tuple
    mycursor.execute(sql, val)
    mydb.commit()

def update_movie(movieId, title, relDate, prodStudio, budget, earnings, ageRating, runtime,genre):

    current = get_movie(movieId)

    movID, curTitle, curRelDate, curProdStudio, curBudget, curEarnings, curAgeRating, curRuntime, curGenre = current

    #checking if same values, if so, keep the current value
    updTitle = title if title.strip() else curTitle
    updRelDate = relDate if relDate.strip() else curRelDate
    updProdStudio = prodStudio if prodStudio.strip() else curProdStudio
    updBudget = budget if budget.strip() else curBudget
    updEarnings = earnings if earnings.strip() else curEarnings
    updAgeRating = ageRating if ageRating.strip() else curAgeRating
    updRuntime = runtime if runtime.strip() else curRuntime
    updGenre = genre if genre.strip() else curGenre

    sql = "UPDATE Movies SET Title = %s, ReleaseDate = %s, ProductionStudio = %s, Budget = %s, Earnings = %s, AgeRating = %s, Runtime = %s, Genre = %s WHERE MovieID = %s"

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

def filter_by_id(movID):
    sql = "SELECT * FROM Movies WHERE MovieID = %s"
    val = (movID,)
    mycursor.execute(sql, val)
    result = mycursor.fetchall()
    return result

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
