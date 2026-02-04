countries = ('Tanzania', 'Kenya', 'Uganda', 'Rwanda', 'Burundi')
#Accessing the first element of the tuple(Indexing)
print(countries[0])
#Accseing the second last element of the tuple
print(countries[-2])

#Extracting a portion of a tuple(Slicing)
print(countries[1:4]) # Extract the second to fourth element
print(countries[2:])  # Extracts every element from the third element

#Counting how many times an item appear in a tuple
print(countries.count('Kenya'))

#Returns the position of an item from a tuple
print(countries.index('Tanzania'))