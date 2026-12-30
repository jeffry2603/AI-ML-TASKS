# Manage a queue of orders.
orders = ["Tea", "Dosa"]
orders.extend(["Tea", "Juice"])
orders.insert(0, "Coffee")
orders.append("Toast")
orders.remove("Juice")
print("Served", orders.pop(0))
print("Tea orders", orders.count("Tea"))
print("Position of Dosa", orders.index("Dosa") + 1)

# Sort a copy so the queue stays in arrival order.
report = orders.copy()
report.sort()
print("Alphabetical", report)
report.reverse()
print("Reverse alphabetical", report)
print("Original queue", orders)
orders.clear()
print("After closing", orders)
