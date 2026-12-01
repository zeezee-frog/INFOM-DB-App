import re
from datetime import datetime
from tkinter import messagebox

import driver as driver
import actor_data as ad

# [ HELPER FUNCTIONS ]
def get_actors():
    formula = ad.getAll()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names

def get_ids():
    formula = ad.getIDs()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return result

def get_attributes(actorID):
    formula = ad.getActorAttributes()
    
    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actorID,))
        actor = cursor.fetchone()

    actID, name, nationality, birth, gender = actor

    return actID, name, nationality, birth, gender

def add_name_empty(input):
    if not input.get().strip():
        return False

    return True

def is_valid_date(input):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", input):
        return False

    try:
        datetime.strptime(input, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def has_id(id):
    if id is None:
        return False

    return True

def is_num(input):
    if not input or not input.isdigit():
        return False

    return True

def has_choice(input):
    if not input.get():
        return False

    return True


# Add Actor Record
def add_actor(name, nationality, birth, gender):
    # Makes it so that an actor record at least has a name
    if not add_name_empty(name):
        messagebox.showerror(title="No Name Value Error", message="Please input a name for the Actor/Actress")
        return False
    
    # Checks if there is an input for the birthdate and the input is of invalid format
    if birth.get().strip() and not is_valid_date(birth.get().strip()):
        messagebox.showerror(title="Birthdate Format Error", message="Please input a valid birthdate with the format YYYY-MM-DD")
        return False
    
    formula = ad.addActor()

    # Default NULL values if no input
    newNation = None if not nationality.get().strip() else nationality.get()
    newBirth = None if not birth.get().strip() else birth.get()
    newGender = None if gender.get() == '' else gender.get()

    record = (name.get(), newNation, newBirth, newGender)

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, record)

    driver.mydb.commit()

    return True

# Update Actor Record
def update_actor(actID, name, nationality, birth, gender):
    if not has_id(actID): 
        messagebox.showerror(title="Missing ID Error", message="Please choose an Actor/Actress from the dropdown")
        return False
    
    if birth.get().strip() and not is_valid_date(birth.get().strip()):
        messagebox.showerror(title="Birthdate Format Error", message="Please input a valid birthdate with the format YYYY-MM-DD")
        return False
    
    with driver.mydb.cursor() as cursor:
        cursor.execute(ad.getCurrAttributes(), (actID,))
        current = cursor.fetchone()
    
    curName, curNation, curBirth, curGen = current

    formula = ad.updateActor()

    updName = curName if not name.get().strip() else name.get()
    updNationality = curNation if not nationality.get().strip() else nationality.get()
    updBirth = curBirth if not birth.get().strip() else birth.get()
    updGender = curGen if gender.get() == '' else gender.get()

    updRecord = (updName, updNationality, updBirth, updGender, actID)

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, updRecord)

    driver.mydb.commit()

    return True

# Delete Actor Record
def delete_actor(actID):
    if not has_id(actID): 
        messagebox.showerror(title="Missing ID Error", message="Please choose an Actor/Actress from the dropdown")
        return False
    
    formula = ad.deleteActor()
    
    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actID,))

    driver.mydb.commit()

    return True

# View Actor Record
def view_actor(filter, condition):
    # Case for when no filter is applied
    if filter == '':
        formula = ad.viewAll()

        with driver.mydb.cursor() as cursor:
            cursor.execute(formula)
            result = cursor.fetchall()

        return result
    

    # Checks what filter was applied
    if filter == "ActorID":
        if condition == '':
            messagebox.showerror(title="Empty Input", message="Please select a choice")
            return False

        formula = ad.viewActor()
    
    elif filter == "Number of Awards":
        if not is_num(condition):
            messagebox.showerror(title="Invalid Input", message="Please input an integer")
            return False

        formula = ad.viewWinsFilter()

    elif filter == "Number of Movies":
        if not is_num(condition):
            messagebox.showerror(title="Invalid Input", message="Please input an integer")
            return False

        formula = ad.viewMoviesFilter()

    elif filter == "Winner from a Specific Organization":
        if condition == '':
            messagebox.showerror(title="Empty Input", message="Please select a choice")
            return False
        
        formula = ad.viewOrgFilter()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (condition,))
        result = cursor.fetchall()

    return result

def get_orgs():
    formula = ad.distinctOrgs()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return [row[0] for row in result]