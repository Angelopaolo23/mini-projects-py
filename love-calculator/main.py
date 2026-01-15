print("Welcome to the Love Calculator!")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")

mix_names = name1 + name2
mix_names = mix_names.lower()
true_score = mix_names.count('t') + mix_names.count('r') + mix_names.count('u') + mix_names.count('e')
love_score = mix_names.count('l') + mix_names.count('o') + mix_names.count('v') + mix_names.count('e')
final_score = int(str(true_score) + str(love_score))

if final_score < 10 or final_score > 90:
    print(f'Your score is {final_score}, you go together like coke and mentos.')
elif 40 < final_score < 50:
    print(f'Your score is {final_score}, you are alright together.')
else:
    print(f'Your score is {final_score}.')
