# AI-generated practice example
branch = "Lake Road"
opening_hours = (9, 18)
catalogue = {"Poetry": 4, "Science": 2}
requests = ["Poetry", "Science", "Poetry"]
is_open = opening_hours[0] <= 15 < opening_hours[1]
if is_open:
    for section in requests:
        if catalogue.get(section, 0) > 0:
            catalogue[section] -= 1
print(branch, "Sections requested", sorted(set(requests)))
print("Books left", catalogue)
