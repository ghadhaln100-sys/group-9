student ={"Alice":78,"Bob":65, "Carol":82, "David":59}
print(student.get("Bob")) # to access item/elements in dictionary

print(student.keys()) # it returns all keys

print(student.values()) # it returns all values

print(student.items()) # it returns all keys and values
student.update({"Bob":23})#it updates it changes item
print(student)

print(student.pop("Bob")) # pop remove item by keys
print(student)