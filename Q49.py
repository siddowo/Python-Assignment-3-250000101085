t = (10, 20, 30)
# t[0] = 99  # Raises TypeError because tuples are immutable

modified_t = (99,) + t[1:]
print("Original tuple:", t)
print("Modified tuple:", modified_t)