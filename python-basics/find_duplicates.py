numbers = [4, 6, 4, 8, 9, 6, 10]

duplicates = []

for number in numbers:
    if numbers.count(number) > 1 and number not in duplicates:
        duplicates.append(number)

print(duplicates)
