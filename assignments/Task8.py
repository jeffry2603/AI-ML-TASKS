# Read parts of a receipt and a work schedule.
receipt = "CAFE-307"
print(receipt[:4], receipt[5:], receipt[::-1])
sales = [70, 45, 30, 80, 55, 40, 90]
print("Middle three", sales[2:5])
print("Alternate days", sales[::2])
print("Last three", sales[-3:])

week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
print("Working days", week[:5], "Weekend", week[5:])

# Assume the month starts on Monday.
dates = list(range(1, 31))
working_days = []
for start in range(0, len(dates), 7):
    working_days.extend(dates[start:start + 5])
print("Working dates", working_days)
