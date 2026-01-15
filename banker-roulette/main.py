import random

# Split string method
names_string = input("Give me everybody's names, separated by a comma. ")
names = names_string.split(", ")

print(len(names))
random_number = random.randint(0, len(names))
selected_name = names[random_number - 1]
print(random_number)
print(f'{selected_name} is going to buy the meal today!')
