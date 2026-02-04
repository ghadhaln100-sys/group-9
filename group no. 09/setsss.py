languages = {"Python", "Java", "C++", "JavaScript", "Go"}
more_languages = {"PHP", "Python", "C#"}

# add(): add an element to the set
languages.add("C+") # add C+ to the set
print("changes after add C+ is: ",languages)

# remove(): this method remove a specified element from the set
languages.remove("Go") # we have remove Go from the set
print("after remove Go we remain with: ",languages)

# discard(): removes a specific element from the set, Does NOT raise an error if the element is not found
languages.discard("Java")  # we have just remove python from the set
print("after discard Java we remain with: ",languages)
languages.discard("programming") # we have remove the word programming which is not from the set
print("after discard programming we remain with: ",languages)

# union(): Combines two sets and returns a new set with all unique elements
all_languages = languages.union(more_languages)
print("Union:", all_languages)

# intersection(): Returns a new set with elements common to both sets
common_languages = languages.intersection(more_languages)
print("Intersection:", common_languages)

# difference(): Returns a new set with elements in the first set that are not in the second set
unique_languages = languages.difference(more_languages)
print("Difference:", unique_languages)



