# Initial guest list
guests = ["Alice", "Bob", "Charlie", "David", "Eve"]
print("Initial list:", guests)

# 1. Add Frank to the end
guests.append("Frank")

# 2. Add Grace to the front
guests.insert(0, "Grace")

# 3. Replace Charlie with Chuck
index = guests.index("Charlie")
guests[index] = "Chuck"

# 4. Remove the person at index 3
person_to_remove = guests[3]
guests.remove(person_to_remove)

# 5. Print final results
print("Final list:", guests)
print("Total guests:", len(guests))