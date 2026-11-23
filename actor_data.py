def getAll():   # Used for populating the dropboxes
    return "SELECT ActorID, Name FROM Actors ORDER BY Name, ActorID"

def getIDs():
    return "SELECT ActorID FROM Actors"

def getActorAttributes():   # Gets the attributes of a record from the table
    return "SELECT * FROM Actors WHERE ActorID = %s"

# Adding a Record
def addActor():
    return "INSERT INTO Actors (Name, Nationality, Birthdate, Gender) VALUES (%s, %s, %s, %s)"

# Updating a Record
def updateActor():
    return "UPDATE Actors SET Name = %s, Nationality = %s, Birthdate = %s, Gender = %s WHERE ActorID = %s"

def getCurrAttributes():
    return "SELECT Name, Nationality, Birthdate, Gender FROM Actors WHERE ActorID = %s"

# Deleting a Record
def deleteActor():
    return "DELETE FROM Actors WHERE ActorID = %s"

# Viewing Records
def viewAll():
    return "SELECT * FROM Actors"


def viewActor():
    return "SELECT * FROM Actors WHERE ActorID = %s"

def viewWinsFilter():
    return """
        SELECT a.ActorID, a.Name, COUNT(DISTINCT aw.AwardID) AS num_awards, a.Nationality, a.Birthdate, a.Gender
        FROM Actors a JOIN Awards aw ON a.ActorID = aw.RecipientActorID
        GROUP BY a.ActorID
        HAVING num_awards >= %s
    """

def viewMoviesFilter():
    return """
        SELECT a.ActorID, a.Name, COUNT(DISTINCT c.MovieID) AS num_movies, a.Nationality, a.Birthdate, a.Gender
        FROM Actors a JOIN Casts c ON a.ActorID = c.ActorID
        GROUP BY a.ActorID
        HAVING num_movies >= %s
    """

def viewOrgFilter():
    return """
        SELECT a.ActorID, a.Name, aw.Organization, a.Nationality, a.Birthdate, a.Gender
        FROM Actors a JOIN Awards aw ON a.ActorID = aw.RecipientActorID
        WHERE Organization = %s
    """

def distinctOrgs():
    return "SELECT DISTINCT Organization FROM Awards"