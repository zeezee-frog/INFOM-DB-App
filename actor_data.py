def getAll():   # Used for populating the dropboxes
    return "SELECT ActorID, Name FROM Actors ORDER BY Name, ActorID"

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

# [ALL FUNCTIONS BELOW ARE WORK IN PROGRESS]
def viewWinsFilter():
    return "SELECT * FROM Actors JOIN Awards ON Actors.ActorID = Awards.ActorID GROUP BY Actors.ActorID HAVING Awards.AwardID >= %s"

def viewMoviesFilter():
    return "SELECT * FROM Actors JOIN Casts ON Actors.ActorID = Casts.ActorID GROUP BY Actors.ActorID HAVING Casts.CastID >= %s"

def viewOrgFilter():
    return "SELECT * FROM Actors JOIN Awards ON Actors.ActorID = Awards.ActorID WHERE Organization = %s"