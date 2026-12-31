# AI-generated practice example
# A default of [] would share one list between calls.
def borrow(title, books=None):
    if books is None:
        books = []
    books.append(title)
    return books


# Another option is to return a new list without changing the old one.
def new_list(title, previous=()):
    return list(previous) + [title]


maya = borrow("The Jungle Book")
dev = borrow("Treasure Island")
borrow("Heidi", maya)
print(maya, dev)
print(new_list("Peter Pan", dev))
assert len(dev) == 1 and maya is not dev
