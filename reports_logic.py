from tkinter import messagebox
import re
import driver as driver
import reports_data as rd

def get_movie_report(start, end):
    if not start.isdigit() or not end.isdigit():
        messagebox.showerror(title="Invalid Input", message="Please put a valid input for both the start and end years")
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

def get_filmography_actors():
    formula = rd.filmographyActors()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names

def get_filmography_report(actorID, start, end):
    if actorID is None:
        messagebox.showerror(title="Missing Actor Error", message="Please choose an Actor/Actress from the dropdown")
        return False

    start = start.strip()
    end = end.strip()

    if not re.fullmatch(r"[0-9]{4}", start) or not re.fullmatch(r"[0-9]{4}", end):
        messagebox.showerror(title="Invalid Year Error", message="Please input the Start Year and End Year as 4-digit years (e.g. 2005)")
        return False

    if int(start) > int(end):
        messagebox.showerror(title="Invalid Year Range", message="The Start Year cannot be later than the End Year")
        return False

    formula = rd.filmographyReport()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actorID, int(start), int(end)))
        result = cursor.fetchall()

    return result

def get_personal_awards(actorID):
    formula = rd.personalAwards()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actorID,))
        result = cursor.fetchone()

    return result[0]

def get_award_organizations():

    formula = rd.awardOrganizations()

    with driver.mydb.cursor() as cursor:

        cursor.execute(formula)

        result = cursor.fetchall()

    return [record[0] for record in result]


def get_award_years():

    formula = rd.awardYears()

    with driver.mydb.cursor() as cursor:

        cursor.execute(formula)

        result = cursor.fetchall()

    return [record[0] for record in result]


def get_award_report(
        organization,
        year):

    if organization == "":
        messagebox.showerror(
            title="Missing Organization",
            message="Please select an organization."
        )
        return False

    if year == "":
        messagebox.showerror(
            title="Missing Year",
            message="Please select a year."
        )
        return False

    year = int(year)

    formula = rd.awardReport()

    with driver.mydb.cursor() as cursor:

        cursor.execute(
            formula,
            (organization, year)
        )

        report = cursor.fetchall()

        cursor.execute(
            rd.awardCategoryTotals(),
            (organization, year)
        )

        summary = cursor.fetchall()

        cursor.execute(
            rd.awardTotal(),
            (organization, year)
        )

        total = cursor.fetchone()[0]

    return report, summary, total