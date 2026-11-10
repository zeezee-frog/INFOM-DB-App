import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host = os.getenv("DB_HOST", "localhost"),
    user = os.getenv("DB_USER", "root"),
    password = os.getenv("DB_PASSWORD", ""),
    database = os.getenv("DB_NAME", "letterboxd"),
    autocommit = True
)

mycursor = mydb.cursor()

def insert_cast(movie_id, actor_id, character_role, role_type):
    sqlFormula = """INSERT INTO Casts (MovieID, ActorID, CharacterRole, RoleType) 
                    VALUES (%s, %s, %s, %s)"""
    mycursor.execute(sqlFormula, (movie_id, actor_id, character_role, role_type))
    return mycursor.lastrowid

def update_cast(cast_id, movie_id, actor_id, character_role, role_type):
    sqlFormula = """UPDATE Casts 
                    SET MovieID = %s,
                    ActorID = %s,
                    CharacterRole = %s,
                    RoleType = %s
                    WHERE CastID = %s
        """
    mycursor.execute(sqlFormula, (movie_id, actor_id, character_role, role_type, cast_id))

def delete_cast(cast_id):
    sqlFormula = """DELETE FROM Casts 
                    WHERE CastID = %s"""
    mycursor.execute(sqlFormula, (cast_id,))

def fetch_cast(cast_id):
    sqlFormula = """SELECT c.CastID, c.MovieID, m.Title, c.ActorID, a.Name AS ActorName, 
                c.CharacterRole, c.RoleType
                FROM Casts c
                LEFT JOIN Movies m ON m.MovieID = c.MovieID
                LEFT JOIN Actors a ON a.ActorID = c.ActorID
                WHERE c.CastID = %s
        """
    mycursor.execute(sqlFormula, (cast_id,))
    mycursor.fetchone()

def fetch_all_casts():
    sqlFormula = """SELECT c.CastID, c.MovieID, m.Title, c.ActorID, a.Name AS ActorName, 
                c.CharacterRole, c.RoleType
                FROM Casts c
                LEFT JOIN Movies m ON m.MovieID = c.MovieID
                LEFT JOIN Actors a ON a.ActorID = c.ActorID
                ORDER BY m.Title, a.Name
        """
    mycursor.execute(sqlFormula)
    return mycursor.fetchall()

def fetch_via_role(role_type):
    sqlFormula = """SELECT c.CastID, c.MovieID, m.Title, c.ActorID, a.Name AS ActorName, 
                c.CharacterRole, c.RoleType
                FROM Casts c
                LEFT JOIN Movies m ON m.MovieID = c.MovieID
                LEFT JOIN Actors a ON a.ActorID = c.ActorID
                WHERE c.RoleType = %s
                ORDER BY m.Title, a.Name
        """
    mycursor.execute(sqlFormula, (role_type,))
    return mycursor.fetchall()
