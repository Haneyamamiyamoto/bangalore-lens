def count_items(items):
    """Return a dictionary of how many times each item appears."""
    result = {}
    for item in items:
      if item in result:
        result[item] += 1
      else:
        result[item] = 1
    return result 

print(count_items(["Drain", "Light", "Drain", "Road", "Light", "Drain"]))
# {'Drain': 3, 'Light': 2, 'Road': 1}