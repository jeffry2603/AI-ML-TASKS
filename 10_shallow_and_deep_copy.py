# AI-generated practice example
from copy import deepcopy

shelves = [["Atlas"], ["Poems"]]
shared = shelves.copy()
independent = deepcopy(shelves)
shelves[0].append("World Maps")
print("Shallow copy", shared)
print("Deep copy", independent)
assert shared[0] is shelves[0]
assert independent[0] is not shelves[0]
