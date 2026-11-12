


def getAll():
    return """SELECT c.CastID, CONCAT(m.Title, " - ", a.Name)
              FROM Casts c
              LEFT JOIN Movies m ON m.MovieID = c.MovieID
              LEFT JOIN Actors a ON a.ActorID = c.ActorID
              ORDER BY m.Title, a.Name
        """

def getMovies():
    return """ SELECT MovieID, Title
               FROM Movies
               ORDER BY Title
        """

def getActors():
    return """ SELECT ActorID, Name
               FROM Actors
               ORDER BY Name
        """

def getCastAttributes():
    return """ SELECT c.CastID, m.Title, a.Name, c.CharacterName, c.RoleType
               FROM Casts c
               LEFT JOIN Movies m ON m.MovieID = c.MovieID
               LEFT JOIN Actors a ON a.Actor ID = c.ActorID
               WHERE c.CastID = %s
        """

def getCurrAttributes():
    return """SELECT MovieID, ActorID, CharacterName, RoleType
              FROM Casts 
              WHERE CastID = %s
        """

def checkDuplicate():
    return """SELECT CastID
              FROM Casts
              WHERE MovieID = %s 
              AND ActorID = %s 
              AND CastID <> %s
        """

def insert_cast(movie_id, actor_id, character_role, role_type):
    return """INSERT INTO Casts (MovieID, ActorID, CharacterName, RoleType) 
              VALUES (%s, %s, %s, %s)
        """
 

def update_cast(cast_id, movie_id, actor_id, character_role, role_type):
    return """UPDATE Casts 
                    SET MovieID = %s,
                    ActorID = %s,
                    CharacterName = %s,
                    RoleType = %s
                    WHERE CastID = %s
        """

def delete_cast(cast_id):
    return """DELETE FROM Casts 
              WHERE CastID = %s
        """

def viewAll():
    return """SELECT c.CastID, m.Title, a.Name, c.CharacterName, c.RoleType
              FROM Casts c
              LEFT JOIN Movies m ON m.MovieID = c.MovieID
              LEFT JOIN Actors a ON a.ActorID = c.ActorID
              ORDER BY m.Title, a.Name
        """

def viewIDFilter():
    return """SELECT c.CastID, m.Title, a.Name, c.CharacterName, c.RoleType
              FROM Casts c
              LEFT JOIN Movies m ON m.MovieID = c.MovieID
              LEFT JOIN Actors a ON a.ActorID = c.ActorID
              WHERE c.CastID = %s
        """

def viewRoleTypeFilter():
    return """SELECT c.CastID, m.Title, a.Name, c.CharacterName, c.RoleType
              FROM Casts c
              LEFT JOIN Movies m ON m.MovieID = c.MovieID
              LEFT JOIN Actors a ON a.ActorID = c.ActorID
              WHERE c.RoleType = %s
              ORDER BY m.Title, a.Name
        """
