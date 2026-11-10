import cast_data as data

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

def add_cast(raw):
    return data.insert_cast(movie_id, actor_id, role, role_type)

def get_cast(cast_id):
    cast = data.fetch_cast(cast_id)
    return cast

def update_cast(cast_id, raw):
    get_cast(cast_id)
    data.update_cast(cast_id, movie_id, actor_id, role, role_type)

def delete_cast(cast_id):
    data.delete_cast(cast_id)




