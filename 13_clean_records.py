# AI-generated practice example
rows = ["  sky atlas ", "", None, "SKY ATLAS", "  river birds  "]
titles = []
for row in rows:
    if not row:
        continue
    title = row.strip().title()
    if title and title not in titles:
        titles.append(title)
print(titles)
