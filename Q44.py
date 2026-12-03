original = [1, 2, 3]
alias = original         # points to the same list
shallow = original.copy()  # creates a separate copy

alias.append(4)
shallow.append(5)

print("Original (affected by alias):", original)
print("Shallow copy (independent):", shallow)