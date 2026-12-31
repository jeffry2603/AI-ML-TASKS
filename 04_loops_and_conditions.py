# AI-generated practice example
days_late = [0, 3, 1, 0, 6]
total_fine = 0
for days in days_late:
    if days > 0:
        total_fine += days * 2
    else:
        print("On time")
print("Total fine in rupees", total_fine)

remaining = len(days_late)
while remaining > 0:
    print("Returns left to process", remaining)
    remaining -= 1
