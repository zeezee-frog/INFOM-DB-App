from tkinter import messagebox

import driver as driver
import reports_data as rd

def get_movie_report(start, end):
    if not start.isdigit():
        messagebox.showerror(title="Invalid Input", message="Plese put a valid input for both the start and end years")
        return False

    if int(start) > int(end):
        messagebox.showerror(title="Invalid Range", message="Starting year cannot be greater than end year")
        return False

    formula = rd.movieReport()
    start_year = f"{start}-01-01"
    end_year = f"{end}-12-31"

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (start_year, end_year))
        result = cursor.fetchall()

    return result