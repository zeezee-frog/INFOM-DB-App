import cast_data as cd
from tkinter import messagebox
import driver as driver

def get_casts():
    formula = cd.getAll()
    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])
    return result, names

def get_movies():
    formula = cd.getMovies()
    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names

def get_actors():
    formula = cd.getActors()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names

def get_attributes(castID):
    formula = cd.getCastAttributes()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (castID,))
        cast = cursor.fetchone()

    # Cast is assigned to a tuple (tuple splitting in a sense)
    cID, movie, actor, role, roleType = cast

    return cID, movie, actor, role, roleType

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

def check_duplicate(movieID, actorID, castID = 0):
    with driver.mydb,cursor() as cursor:
        cursor.execute(cd.checkDuplicate(), (movieID, actorID, castID))
        found = cursor.fetchone()
    return found is not None

ROLE_TYPES = ["Leading", "Supporting", "Cameo"]

class CastError(Exception):
    """A user problem detected..."""

def _id(value, label):
    if isinstance(value, int):
        return value
    try:
        return int(str(value).strip().split(" ")[0])
    except ValueError:
        raise CastError("Please choose a {label}")

def add_cast(movieID, actorID, character, roleType):
    if not has_id(movieID):
        messagebox.showerror(title = "Missing Movie Error", message = "PLease choose a movie from the dropdown list")
        return False

    if not has_id(actorID):
        messagebox.showerror(title = "Missing Actors", message = "Please choose an Actor from the dropdown list")
        return False

    if not character.get().strip():
        messagebox.showerror(title = "No Character Name", message = "Please input the Character Name")
        return False

    if not has_choice(roleType):
        messagebox.showerror(title = "Missing Role Type", message = "Please choose a Role Type from the dropdown list")
        return False

    if check_duplicate(movieID, actorID):
        messagebox.showerror(title = "Duplicate Cast Detected!", message = "This Actor/Actress is already in the cast of this movie")
        return False

    formula = cd.addCast()

    record = (movieID, actorID, character.get().strip(), roleType.get())

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, record)

    driver.mydb.commit()
    return True

def get_cast(cast_id):
    cast = data.fetch_cast(cast_id)
    return cast

def update_cast(castID, moveiID, actorID, character, roleType):
    if not has_id(castID):
        messagebox.showerror(title="Missing ID", message="Please choose a Cast Record from the dropdown list")
        return False

    with driver.mydb.cursor() as cursor:
        cursor.execute(cd.getCurrAttributes(), (castID,))
        current = cursor.fetchone()

    curMovie, curActor, curCharacter, curType = current

    updMovie = curMovie if not has_id(movieID) else MovieID
    updActor = curActor if not has_id(actorID) else actorID
    updCharacter = curCharacter if not character.get().strip() else character.get().strip()
    updType = curType if roleType.get() == '' else roleType.get()

    if check_duplicate(updMovie, updActor, castID):
        messagebox.showerror(title="Duplicate Cast Detected", message="This actor/actress is already in the cast of the movie")
        return False

    formula = cd.update_cast()
    updRecord = (updMovie, updActor, updCharacter, updType, CastID)

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, updRecord)

    driver.mydb.commit()
    return True



def delete_cast(castID):
    if not has_id(castID):
        messagebox.showerror(title="Missing ID", message="Please choose a Cast record from the dropdown list")
        return False

    formula = cd.deleteCast()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (castID,))

    driver.mydb.commit()
    return True

def view_cast(filter, condition):
    if filter == '':
        formula = cd.viewAll()
        with driver.mydb.cursor() as cursor:
            cursor.execute(formula)
            result = cursor.fetchall()
        return result

    if filter == "Cast ID":
        if not is_num(condition):
            messagebox.showerror(title="Invalid input detected", message="Please input an integer")
            return False

        formula = cd.viewIDFilter()

    elif filter == "Role Type":
        if not condition:
            messagebox.showerror(title="No input", message="Please make a selection")
            return False

        formula = cd.viewRoleTypeFilter()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (condtion,))
        result = cursor.fetchall()

    return result
        


    





