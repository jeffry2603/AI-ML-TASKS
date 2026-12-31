# AI-generated practice example
from datetime import date

dates = [date(2026, 12, day) for day in range(1, 31)]
first_saturday = (5 - dates[0].weekday()) % 7
saturdays = dates[first_saturday::7]
sundays = dates[first_saturday + 1::7]
for day in sorted(saturdays + sundays):
    print(day.strftime("%a %d %b"))
assert [day.day for day in saturdays] == [5, 12, 19, 26]
