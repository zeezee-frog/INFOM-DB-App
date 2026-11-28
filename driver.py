import tkinter as tk
import main_menu as m

import mysql.connector  # Used for connecting with the MySQL server and database
import os               # Helps make it so that the code works regardless of who's machine
from dotenv import load_dotenv  # Installation: pip install python-dotenv OR pip3 install python-dotenv
                                # After installing, create a .env file within the same directory as the project
                                # Fill the following details in the .env file:
                                # DB_HOST=localhost
                                # DB_USER=root
                                # DB_PASSWORD=*put your password here*
                                # DB_NAME=letterboxd

load_dotenv()

mydb = mysql.connector.connect(     # Establish a connection with the server
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME", "letterboxd"),
    autocommit = True
)

def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()
    # This loop resets any leftover grid configuration from the previous menu
    for i in range(10):
        frame.rowconfigure(i, weight=0, uniform='', minsize=0)
        frame.columnconfigure(i, weight=0, uniform='', minsize=0)

def main():
    window = tk.Tk()
    window.title("Movie Records")
    window.geometry("1000x1000")

    main_frame = tk.Frame(window, background="#f7eed5")

    main_frame.pack(side="top", expand=True, fill="both")

    m.main_menu(main_frame)

    window.mainloop()

if __name__ == '__main__':
    main()
