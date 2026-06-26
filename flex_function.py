def create_person(first_name, last_name, age=None, gender=None, *, size=1.83, job="taxidermist"):
    """Create a person dictionary with given attributes.

    Args:
        first_name: Required positional.
        last_name: Required positional.
        age: Positional or keyword.
        gender: Positional or keyword.
        size: Keyword-only, default 1.83.
        job: Keyword-only, default "taxidermist".

    Returns:
        Dict with person data.
    """
    return {
        "first_name": first_name,
        "last_name": last_name,
        "age": age,
        "gender": gender,
        "size": size,
        "job": job,
    }
