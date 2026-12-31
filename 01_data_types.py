# AI-generated practice example
# A memoryview can write here because it points to a bytearray.
tag = bytearray(b"B7")
editable = [["Novel"], {"pages": 240}, {"art", "history"}, tag, memoryview(tag)]
fixed = ["Library", 83, 2.75, 4+2j, False, ("A", 5), range(3),
         frozenset({"read"}), b"ISBN", None]

for item in fixed:
    print(item, type(item), "immutable")

for item in editable:
    print(item, type(item), "mutable or writable")

editable[-1][1] = ord("8")
print("Updated tag", tag)
