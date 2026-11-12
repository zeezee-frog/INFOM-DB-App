def movieReport():
    return """
        SELECT m.Title, m.ReleaseDate, m.Genre,
        	   COUNT(a.ActorID) AS num_actors,
               GROUP_CONCAT(CONCAT(a.Name, ' (', COALESCE(c.CharacterRole, 'Unkown'), ')')
        					ORDER BY a.Name SEPARATOR '\n') AS main_cast
        FROM Movies m
        LEFT JOIN Casts c ON m.MovieID = c.MovieID
        LEFT JOIN Actors a ON c.ActorID = a.ActorID
        WHERE m.ReleaseDate BETWEEN %s AND %s
        GROUP BY m.MovieID
        ORDER BY m.ReleaseDate, m.Title
    """