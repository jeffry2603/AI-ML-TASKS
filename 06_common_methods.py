# AI-generated practice example
heading = "  local history  ".strip()
ratings = [4, 5, 3]
ratings.append(5)
print(heading.title(), heading.upper(), heading.split())
print("Average", round(sum(ratings) / len(ratings), 2))
print("Range", min(ratings), max(ratings))
print("Unique ratings", sorted(set(ratings)))
record = {"title": heading.title()}
record.update({"reviews": len(ratings)})
print(record.get("author", "Unknown"), record.items())
