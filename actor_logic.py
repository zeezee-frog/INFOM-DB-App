import driver as driver
import actor_data as ad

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

def get_attributes(actorID):
    formula = ad.getActorAttributes()
    
    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actorID,))
        actor = cursor.fetchone()

    actID, name, nationality, birth, gender = actor

    return actID, name, nationality, birth, gender

# Add Actor Record
def add_actor(name, nationality, birth, gender):
    formula = ad.addActor()
    record = (name.get(), nationality.get(), birth.get(), gender.get())

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, record)

    driver.mydb.commit()

# Update Actor Record
def update_actor(actID, name, nationality, birth, gender):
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

# Delete Actor Record
def delete_actor(actID):
    formula = ad.deleteActor()
    
    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (actID,))

    driver.mydb.commit()

# View Actor Record
def view_actor(filter, condition):
    # Case for when no filter is applied
    if filter == '':
        formula = ad.viewAll()

        with driver.mydb.cursor() as cursor:
            cursor.execute(formula)
            result = cursor.fetchall()

        return result
    
    # [ALL LOGIC BELOW ARE WORK IN PROGRESS]
    # Checks what filter was applied
    if filter == "Number of Awards":
        formula = ad.viewWinsFilter()
    elif filter == "Number of Movies":
        formula = ad.viewMoviesFilter()
    elif filter == "Winner from a Specific Organization":
        formula = ad.viewOrgFilter()

    with driver.mydb.cursor() as cursor:
        cursor.execute(formula, (condition,))
        result = cursor.fetchall()

    return result