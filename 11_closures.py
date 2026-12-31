# AI-generated practice example
def make_fine(rate):
    def calculate(days):
        return rate * days

    return calculate


regular_fine = make_fine(3)
student_fine = make_fine(1)
print("Four days overdue", regular_fine(4), student_fine(4))
