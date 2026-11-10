import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host = os.getenv("DB_HOST", "localhost"),
    user = os.getenv("DB_USER", "root"),
    password = os.getenv("DB_PASSWORD", ""),
    database = os.getenv("DB_NAME", "letterboxd")
)

mycursor = mydb.cursor()

def insert_cast(movie_id, actor_id, character_role, role_type):
    sqlFormula = "INSERT INTO Casts (MovieID, ActorID, CharacterRole, RoleType) VALUES (%s, %s, %s, %s)"
    castInsert = (movie_id, actor_id, character_role, role_type)
    mycursor.execute(sqlFormula, castInsert)
    mydb.commit()

def fetch_cast(cast_id):
    sqlFormula = """SELECT c.CastID, c.MovieID, m.Title, c.ActorID, a.Name AS ActorName, 
                c.CharacterRole, c.RoleType
                FROM Casts c
                LEFT JOIN Movies m ON m.MovieID = c.MovieID
                LEFT JOIN Actors a ON a.ActorID = c.ActorID
                WHERE c.CastID = %s
        """
    mycursor.execute(sqlFormula, cast_id)



