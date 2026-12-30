test_dictionary = {
    'Codingal': 3,
    'is': 2,
    'best': 2,
    'for': 2,
    'Coding': 1
}

print(test_dictionary)

value = input("Enter the value to check its frequency: ")

frequency = test_dictionary.get(value, 0)

print("Frequency:", frequency)