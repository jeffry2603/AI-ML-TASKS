# Keep each trainee's skills separate.
# A default list is created once and reused. None lets us start fresh.
def add_skill(skill, skills=None):
    if skills is None:
        skills = []
    skills.append(skill)
    return skills


first = add_skill("Billing")
second = add_skill("Baking")
add_skill("Serving", first)
print("First trainee", first)
print("Second trainee", second)

# Another option when each trainee starts with just one skill.
def register(skill):
    return [skill]


print(register("Packing"))
print(register("Cleaning"))
