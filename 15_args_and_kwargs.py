# AI-generated practice example
def show_loan(*titles, **details):
    print("Books borrowed", len(titles))
    for title in titles:
        print(title)
    for field, value in details.items():
        print(field, value)


show_loan("Space", "The Moon", member=724, days=14)
