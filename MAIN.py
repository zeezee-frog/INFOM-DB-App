import tkinter as tk
from tkinter import font, ttk, messagebox
import sqlite3


DB_FILE = "letterboxd.db"
ROLE_TYPES = ["Leading", "Supporting", "Cameo"]

# MAIN
def save_cast():
    name = entry.get()
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Casts (CastID, MovieID, ActorID, CharacterRole, RoleType) \
                   VALUES (?, ?, ?, ?, ?)", (castid, movieid, actorid, characterrole, roletype))
    conn.commit()
    conn.close()
    entry.delete(0, tk.END)

def show_cast():
    listbox.delete(0, tk.END)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Casts")
    rows = cursor.fetchall()
    conn.close()
    for row in rows:
        listbox.insert(tk.END, row[0])

def delete_cast():
    selected = listbox.curselection()
    if not selected:
        return
    index = selected[0]
    name = listbox.get(index)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Casts WHERE CastID = ?", (CastID))
    conn.commit()
    conn.close()
    refresh_list()

def refresh_list():
    listbox.delete(0, tk.END)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Casts")
    names = cursor.fetchall()
    conn.close()
    for CastID in Casts:
        listbox.insert(tk.END, name[0])

def update_cast():
    selected = listbox.curselection()
    if not selected:
        return
    new_cast = entry.get().strip()
    if not new_cast:
        return
    index = selected[0]
    current_cast = listbox.get(index)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE Casts SET ActorID = ? WHERE CastID = ?", (new_cast, current_cast))
    conn.commit()
    conn.close

def add_cast():
    new_cast = entry.get().strip()
    if not new_cast:
        return
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO Casts (ActorID) VALUES(?)", (new_cast))
    conn.commit()
    conn.close()
    entry.delete(0, tk.END)
    refresh_list()

def search_cast():
    keyword = entry.get().strip
    if not keyword:
        refresh_list()
        return
    listbox.delete(0, tk.END)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Casts WHERE CastID LIKE ?", ('%' + keyowrd + '%',))
    results = cursor.fetchall()
    conn.close()
    for result in results:
        listbox.insert(tk.END, result[0])

window = tk.Tk()
window.title("Database Application")
window.geometry("1000x700")

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Casts(
        CastID INTEGER PRIMARY KEY AUTOINCREMENT,
        MovieID INTEGER NOT NULL REFERENCES Movies(MovieID) ON DELETE CASCADE,
        ActorID INTEGER NOT NULL REFERENCES Actor(ActorID) ON DELETE CASCADE,
        CharacterRole TEXT,
        RoleType TEXT
    )
    """)
conn.commit()
conn.close()

my_font = font.Font(family="Arial", size=16)
entry = tk.Entry(window, font=my_font)
entry.pack(pady=20, padx=20, fill=tk.X)
saveCastButton = tk.Button(window, text="Save Cast", font=my_font, command=save_cast)
saveCastButton.pack(pady=10, padx=20, fill=tk.X)

showCastButton = tk.Button(window, text="Load Casts", command=show_cast, font=("Helvetica", 14), width=20, height=2)
showCastButton.pack(pady=10)

listbox=tk.Listbox(window, width=30, height=10, font=("Helvetica", 20))
listbox.pack(pady=10)

deleteCastButton = tk.Button(window, text="Delete Selected Cast", command=delete_cast, font=("Helvetica", 14), width=20, height=1)
deleteCastButton.pack(pady=5)

entry = tk.Entry(window, font=("Helvetica", 14), width=30)
entry.pack(pady=10)

updateCastButton = tk.Button(window, text="Update Selected Cast", command=update_cast, font=("Helvetica", 14), width=20, height=1)
updateCastButton.pack(pady=5)

addCastButton = tk.Button(window, text = "Add New Cast", command=add_cast, font=("Helvetica", 14), width=20, height=1)
addCastButton.pack(pady=5)

searchCastButton = tk.Button(window, text="Search Cast", command=search_cast, font=("Helvetica", 14), width=20, height=1)
searchCastButton.pack(pady=5)

window.mainloop()
