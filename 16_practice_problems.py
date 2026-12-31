# AI-generated practice example
word = "bookkeeper"
for letter in word:
    if word.count(letter) == 1:
        print("First unique letter", letter)
        break

# Split a list into pages of three.
books = list(range(101, 109))
for start in range(0, len(books), 3):
    print("Page", books[start:start + 3])

for number in range(1, 16):
    if number % 15 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
