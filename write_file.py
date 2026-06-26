import datetime as dt


def to_do(tasks: list[tuple[dt.date, str]]) -> None:
    """Format and write a to-do list to output.txt.

    Each task is written as a line in the format:
        Weekday DD Month YYYY: task description

    Args:
        tasks: List of (date, description) tuples.
    """
    with open("output.txt", "w") as f:
        for date, task in tasks:
            line = f"{date.strftime('%A %d %B %Y')}: {task}\n"
            f.write(line)
