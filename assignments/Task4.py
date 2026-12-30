import keyword

print("Python keywords", keyword.kwlist)
print("Count", len(keyword.kwlist))

for word in ["order_total", "for", "2cups", "class", "tea_price"]:
    if keyword.iskeyword(word):
        print(word, "is a keyword")
    elif word.isidentifier():
        print(word, "can be a variable name")
    else:
        print(word, "has an invalid format")
