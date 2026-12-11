from datetime import date
import inflect
import sys

p = inflect.engine()


def main():
    birth_str = input("Date of Birth: ")
    try:
        minutes = calculate_minutes(birth_str, date.today())
    except ValueError:
        sys.exit("Invalid date")
    print(format_words(minutes))


def calculate_minutes(birth_str, today):
    birth_date = date.fromisoformat(birth_str)
    diff = today - birth_date
    return diff.days * 24 * 60


def format_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
