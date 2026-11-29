def movieReport():
    return """
        SELECT m.Title, m.ReleaseDate, m.Genre,
        	   COUNT(a.ActorID) AS num_actors,
               GROUP_CONCAT(CONCAT(a.Name, ' (', COALESCE(c.CharacterName, 'Unknown'), ')')
        					ORDER BY a.Name SEPARATOR '\n') AS main_cast
        FROM Movies m
        LEFT JOIN Casts c ON m.MovieID = c.MovieID
        LEFT JOIN Actors a ON c.ActorID = a.ActorID
        WHERE m.ReleaseDate BETWEEN %s AND %s
        GROUP BY m.MovieID
        ORDER BY m.ReleaseDate, m.Title
    """

def filmographyActors():
    return """SELECT ActorID, Name
              FROM Actors
              ORDER BY Name
           """

def filmographyReport():
    return """SELECT m.Title, m.ReleaseDate, m.Genre, c.CharacterName, c.RoleType,
                     (SELECT COUNT(*)
                      FROM Awards w
                      WHERE w.RecipientMovieID = m.MovieID) AS MovieAwards
              FROM Casts c
              JOIN Movies m ON m.MovieID = c.MovieID
              WHERE c.ActorID = %s
                AND YEAR(m.ReleaseDate) BETWEEN %s AND %s
              ORDER BY m.ReleaseDate, m.Title
           """

def personalAwards():
    return """SELECT COUNT(*)
              FROM Awards
              WHERE RecipientActorID = %s
           """

def awardOrganizations():

    return """
        SELECT DISTINCT Organization
        FROM Awards
        ORDER BY Organization
    """

def awardYears():

    return """
        SELECT DISTINCT Year
        FROM Awards
        ORDER BY Year DESC
    """

def awardReport():

    return """
        SELECT
            aw.AwardCategory,
            aw.AwardType,

            CASE
                WHEN aw.RecipientActorID IS NOT NULL
                    THEN a.Name
                ELSE m.Title
            END AS Recipient

        FROM Awards aw

        LEFT JOIN Actors a
            ON aw.RecipientActorID = a.ActorID

        LEFT JOIN Movies m
            ON aw.RecipientMovieID = m.MovieID

        WHERE aw.Organization = %s
        AND aw.Year = %s

        ORDER BY aw.AwardCategory
    """

def awardCategoryTotals():

    return """
        SELECT AwardCategory,
               COUNT(*)

        FROM Awards

        WHERE Organization = %s
        AND Year = %s

        GROUP BY AwardCategory

        ORDER BY AwardCategory
    """

def awardTotal():

    return """
        SELECT COUNT(*)

        FROM Awards

        WHERE Organization = %s
        AND Year = %s
    """