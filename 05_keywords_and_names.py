# AI-generated practice example
import keyword

print(len(keyword.kwlist), keyword.kwlist)
for candidate in ["book_id", "return", "3books", "shelf_no"]:
    if keyword.iskeyword(candidate):
        print(candidate, "reserved keyword")
    elif candidate.isidentifier():
        print(candidate, "valid variable name")
    else:
        print(candidate, "invalid name")
