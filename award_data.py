# award_data.py

# ===== HELPER FUNCTIONS =====

def getAll():
    return """
        SELECT AwardID, AwardCategory, Organization, Year
        FROM Awards
        ORDER BY Year DESC, Organization, AwardCategory
    """

def getIDs():
    return """
        SELECT AwardID
        FROM Awards
        ORDER BY AwardID
    """

def getActors():
    return """
        SELECT ActorID, Name
        FROM Actors
        ORDER BY Name
    """

def getMovies():
    return """
        SELECT MovieID, Title
        FROM Movies
        ORDER BY Title
    """

def getAwardAttributes():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE AwardID = %s
    """

def getCurrAttributes():
    return """
        SELECT AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE AwardID = %s
    """


# ===== ADD RECORD =====

def addAward():
    return """
        INSERT INTO Awards
        (
            AwardCategory,
            AwardType,
            Organization,
            Year,
            RecipientActorID,
            RecipientMovieID,
            AssociatedMovieID
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """


# ===== UPDATE RECORD =====

def updateAward():
    return """
        UPDATE Awards
        SET AwardCategory = %s,
            AwardType = %s,
            Organization = %s,
            Year = %s,
            RecipientActorID = %s,
            RecipientMovieID = %s,
            AssociatedMovieID = %s
        WHERE AwardID = %s
    """


# ===== DELETE RECORD =====

def deleteAward():
    return """
        DELETE FROM Awards
        WHERE AwardID = %s
    """


# ===== VIEW RECORDS =====

def viewAll():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        ORDER BY Year DESC, Organization
    """

def viewAwardID():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE AwardID = %s
    """

def viewCategoryFilter():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE AwardCategory = %s
        ORDER BY Year DESC
    """

def viewTypeFilter():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE AwardType = %s
        ORDER BY Year DESC
    """

def viewOrganizationFilter():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE Organization = %s
        ORDER BY Year DESC
    """

def viewYearFilter():
    return """
        SELECT AwardID,
               AwardCategory,
               AwardType,
               Organization,
               Year,
               RecipientActorID,
               RecipientMovieID,
               AssociatedMovieID
        FROM Awards
        WHERE Year = %s
        ORDER BY Organization, AwardCategory
    """


# ===== DROPDOWN VALUES =====

def distinctCategories():
    return """
        SELECT DISTINCT AwardCategory
        FROM Awards
        WHERE AwardCategory IS NOT NULL
        ORDER BY AwardCategory
    """

def distinctTypes():
    return """
        SELECT DISTINCT AwardType
        FROM Awards
        WHERE AwardType IS NOT NULL
        ORDER BY AwardType
    """

def distinctOrganizations():
    return """
        SELECT DISTINCT Organization
        FROM Awards
        WHERE Organization IS NOT NULL
        ORDER BY Organization
    """

def distinctYears():
    return """
        SELECT DISTINCT Year
        FROM Awards
        WHERE Year IS NOT NULL
        ORDER BY Year DESC
    """


# ===== AWARD REPORT =====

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

def totalAwardsReport():
    return """
        SELECT COUNT(*)
        FROM Awards
        WHERE Organization = %s
        AND Year = %s
    """

def categorySummaryReport():
    return """
        SELECT AwardCategory,
               COUNT(*) AS Winners
        FROM Awards
        WHERE Organization = %s
        AND Year = %s
        GROUP BY AwardCategory
        ORDER BY AwardCategory
    """