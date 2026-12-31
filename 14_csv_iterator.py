# AI-generated practice example
import csv
from io import StringIO

# An in-memory CSV keeps this example usable offline.
source = StringIO("title,copies\nWildlife,4\nOceans,7\n")
reader = csv.DictReader(source)
records = iter(reader)
print("First record", next(records))
for row in records:
    print("Next record", row)
print("Finished", next(records, None))
