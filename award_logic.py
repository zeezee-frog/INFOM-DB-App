# award_logic.py

from tkinter import messagebox
import award_data as ad
import driver as driver


# ===== HELPER FUNCTIONS =====

def get_awards():

    formula = ad.getAll()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(
            f"{record[1]} ({record[2]}, {record[3]})"
        )

    return result, names


def get_ids():

    formula = ad.getIDs()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return result


def get_actors():

    formula = ad.getActors()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names


def get_movies():

    formula = ad.getMovies()

    result = []
    names = []

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    for record in result:
        names.append(record[1])

    return result, names


def get_categories():

    formula = ad.distinctCategories()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return [record[0] for record in result]


def get_types():

    formula = ad.distinctTypes()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return [record[0] for record in result]


def get_organizations():

    formula = ad.distinctOrganizations()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return [record[0] for record in result]


def get_years():

    formula = ad.distinctYears()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula)
        result = cursor.fetchall()

    return [record[0] for record in result]


def get_attributes(awardID):

    formula = ad.getAwardAttributes()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (awardID,))
        award = cursor.fetchone()

    return award


# ===== VALIDATION =====

def has_id(value):

    return value is not None


def is_year(year):

    if not year:
        return False

    return year.isdigit()


# ===== ADD AWARD =====

def add_award(category,
              award_type,
              organization,
              year,
              actorID,
              recipientMovieID,
              associatedMovieID):

    if not category.get().strip():

        messagebox.showerror(
            title="Missing Award Category",
            message="Please enter an Award Category"
        )

        return False

    if not award_type.get().strip():

        messagebox.showerror(
            title="Missing Award Type",
            message="Please choose an Award Type"
        )

        return False

    if not organization.get().strip():

        messagebox.showerror(
            title="Missing Organization",
            message="Please enter an Organization"
        )

        return False

    if not is_year(year.get().strip()):

        messagebox.showerror(
            title="Invalid Year",
            message="Please enter a valid year"
        )

        return False

    # exactly one recipient rule

    if actorID is None and recipientMovieID is None:

        messagebox.showerror(
            title="No Recipient",
            message="Please select either an Actor or Movie recipient"
        )

        return False

    if actorID is not None and recipientMovieID is not None:

        messagebox.showerror(
            title="Multiple Recipients",
            message="An award can only have one recipient"
        )

        return False

    if actorID is None:
        associatedMovieID = None

    record = (
        category.get().strip(),
        award_type.get().strip(),
        organization.get().strip(),
        int(year.get().strip()),
        actorID,
        recipientMovieID,
        associatedMovieID
    )

    formula = ad.addAward()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, record)

    driver.mydb.commit()

    return True


# ===== UPDATE AWARD =====

def update_award(awardID,
                 category,
                 award_type,
                 organization,
                 year,
                 actorID,
                 recipientMovieID,
                 associatedMovieID):

    if not has_id(awardID):

        messagebox.showerror(
            title="Missing Award",
            message="Please select an Award Record"
        )

        return False

    with driver.mydb.cursor() as cursor:

        cursor.execute(
            ad.getCurrAttributes(),
            (awardID,)
        )

        current = cursor.fetchone()

    (curCategory,
     curType,
     curOrg,
     curYear,
     curActor,
     curMovie,
     curAssocMovie) = current

    updCategory = (
        curCategory
        if not category.get().strip()
        else category.get().strip()
    )

    updType = (
        curType
        if not award_type.get().strip()
        else award_type.get().strip()
    )

    updOrg = (
        curOrg
        if not organization.get().strip()
        else organization.get().strip()
    )

    updYear = (
        curYear
        if not year.get().strip()
        else int(year.get().strip())
    )

    updActor = curActor if actorID is None else actorID
    updMovie = curMovie if recipientMovieID is None else recipientMovieID

    if updActor is not None and updMovie is not None:

        messagebox.showerror(
            title="Multiple Recipients",
            message="An award may only have one recipient"
        )

        return False

    if updActor is None and updMovie is None:

        messagebox.showerror(
            title="Missing Recipient",
            message="An award must have one recipient"
        )

        return False

    updAssociatedMovie = (
        curAssocMovie
        if associatedMovieID is None
        else associatedMovieID
    )

    if updActor is None:
        updAssociatedMovie = None

    formula = ad.updateAward()

    record = (
        updCategory,
        updType,
        updOrg,
        updYear,
        updActor,
        updMovie,
        updAssociatedMovie,
        awardID
    )

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, record)

    driver.mydb.commit()

    return True


# ===== DELETE AWARD =====

def delete_award(awardID):

    if not has_id(awardID):

        messagebox.showerror(
            title="Missing Award",
            message="Please select an Award Record"
        )

        return False

    formula = ad.deleteAward()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (awardID,))

    driver.mydb.commit()

    return True


# ===== VIEW AWARDS =====

def view_award(filter_val, condition):

    if filter_val == "":

        formula = ad.viewAll()

        with driver.mydb.cursor() as cursor:
            cursor.execute(formula)
            result = cursor.fetchall()

        return result

    if filter_val == "AwardID":

        if condition == "":
            messagebox.showerror(
                title="Missing AwardID",
                message="Please choose an AwardID"
            )
            return False

        formula = ad.viewAwardID()

    elif filter_val == "AwardCategory":

        formula = ad.viewCategoryFilter()

    elif filter_val == "AwardType":

        formula = ad.viewTypeFilter()

    elif filter_val == "Organization":

        formula = ad.viewOrganizationFilter()

    elif filter_val == "Year":

        formula = ad.viewYearFilter()

    else:
        return False

    with driver.mydb.cursor() as cursor:

        cursor.execute(
            formula,
            (condition,)
        )

        result = cursor.fetchall()

    return result