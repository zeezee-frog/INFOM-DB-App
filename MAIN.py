import tkinter as tk
from tkinter import font
import sqlite3

# TIER 3 (DATABASE)

DB_FILE = "letterboxd.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS Casts(
    CastID INTEGER PRIMARY KEY AUTOINCREMENT,
    MovieID INTEGER NOT NULL REFERENCES Movies(MovieID) ON DELETE CASCADE,
    ActorID INTEGER NOT NULL REFERENCES Actor(ActorID) ON DELETE CASCADE,
    CharacterRole TEXT,
    RoleType TEXT
    );
"""
# (MovieID, ActorID, CharacterRole, RoleType) - every actor appears at least once
CASTS = [
    (1, 1, "Alex Browning", "Leading"), (1, 2, "Clear Rivers", "Leading"),
    (1, 3, "Carter Horton", "Leading"), (1, 4, "Valerie Lewton", "Leading"),
    (1, 5, "Agent Weine", "Supporting"), (1, 6, "Agent Schreck", "Supporting"),

    (2, 7, "Kimberly Corman", "Leading"), (2, 2, "Clear Rivers", "Leading"),
    (2, 8, "Mr. Bludworth", "Leading"), (2, 9, "Thomas Burke", "Leading"),
    (2, 10, "Isabella Hudson", "Supporting"), (2, 11, "Mr. Corman", "Supporting"),

    (3, 12, "Wendy Christensen", "Leading"), (3, 13, "Kevin Fischer", "Leading"),
    (3, 14, "Ian Mckinley", "Leading"), (3, 15, "Erin", "Leading"),
    (3, 16, "Jason Wise", "Supporting"), (3, 17, "Julie Christensen", "Supporting"),
    (3, 18, "Ashlyn Halperin", "Supporting"), (3, 19, "Amber", "Supporting")
]


# TIER 2 (APPLICATION LOGIC)

ROLE_TYPES = ["Leading", "Supporting", "Cameo"]
AGE_RATINGS = ["G", "PG", "PG-13", "R", "R-18"]
AWARD_TYPES = ["Critics", "Festival", "Industry", "Audience"]
AWARD_ORGANIZATIONS = ["Oscars", "Sundance", "MTV"]
GENDERS = ["Male", "Female", "Other"]

def filmography_report(v):
    actor_id = int(v[0].split(" - ")[0])
    y1, y2 = sorted((int(v[1]), int(v[2])))
    _, rows = run("""
        SELECT m.Title, m.ReleaseDate, COUNT(w.AwardID) AS MovieAwards, 
                m.Genre, c.CharacterRole, c.RoleType
        FROM Casts c
        JOIN Movies m ON m.MovieID = c.MovieID
        LEFT JOIN Awards w ON w.RecipientMovieID = m.MovieID
        WHERE c.ActorID = ?
        AND CAST(strftime('%Y', m.ReleaseDate) AS INTEGER) BETWEEN ? AND ?
        GROUP BY c.CastID
        ORDER BY m.ReleaseDate""", (actor_id, y1, y2))
    own = run("""SELECT COUNT(*) 
                FROM Awards
                WHERE RecipientActorID = ?""", (actor_id,)) [1][0][0]
    movie_awards = sum(r[2] for r in rows)
    return rows, (f"Total movies ({y1}-{y2}): {len(rows)}\n"
                  f"Total movie awards won: {movie_awards}\n"
                  f"Personal awards won by the actor: {own}")



