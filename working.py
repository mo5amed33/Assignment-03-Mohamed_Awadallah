import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM) to ([1-9]|1[0-2])(?::([0-5][0-9]))? (AM|PM)$"
    match = re.search(pattern, s)
    if not match:
        raise ValueError("Invalid format")

    start_hour, start_min, start_period, end_hour, end_min, end_period = match.groups()

    start_time = format_24(int(start_hour), start_min, start_period)
    end_time = format_24(int(end_hour), end_min, end_period)

    return f"{start_time} to {end_time}"


def format_24(hour, minute, period):
    minute = int(minute) if minute else 0

    if period == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12

    return f"{hour:02d}:{minute:02d}"


if __name__ == "__main__":
    main()
