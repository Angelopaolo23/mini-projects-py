logo = """
      ::::::::  :::    ::: :::::::::: ::::::::   ::::::::      ::::::::::: :::    ::: ::::::::::          ::::    ::: :::    :::   :::   :::   :::::::::  :::::::::: ::::::::: 
    :+:    :+: :+:    :+: :+:       :+:    :+: :+:    :+:         :+:     :+:    :+: :+:                 :+:+:   :+: :+:    :+:  :+:+: :+:+:  :+:    :+: :+:        :+:    :+: 
   +:+        +:+    +:+ +:+       +:+        +:+                +:+     +:+    +:+ +:+                 :+:+:+  +:+ +:+    +:+ +:+ +:+:+ +:+ +:+    +:+ +:+        +:+    +:+  
  :#:        +#+    +:+ +#++:++#  +#++:++#++ +#++:++#++         +#+     +#++:++#++ +#++:++#            +#+ +:+ +#+ +#+    +:+ +#+  +:+  +#+ +#++:++#+  +#++:++#   +#++:++#:    
 +#+   +#+# +#+    +#+ +#+              +#+        +#+         +#+     +#+    +#+ +#+                 +#+  +#+#+# +#+    +#+ +#+       +#+ +#+    +#+ +#+        +#+    +#+    
#+#    #+# #+#    #+# #+#       #+#    #+# #+#    #+#         #+#     #+#    #+# #+#                 #+#   #+#+# #+#    #+# #+#       #+# #+#    #+# #+#        #+#    #+#     
########   ########  ########## ########   ########          ###     ###    ### ##########          ###    ####  ########  ###       ### #########  ########## ###    ###      
"""
import random
def guessing_game():
    random_number = random.randint(1, 100)
    print(logo)
    print(f' EL NUMERO RANDOM ES: {random_number}')

    print('Welcome to the Number Guessing Game!')
    print("I'm thinking of a number between 1 and 100.")

    def difficulty():
        difficulty_choice = input("Choose a difficulty. Type 'easy' or 'hard' : ").lower()
        if difficulty_choice == 'easy':
            return 0
        elif difficulty_choice == 'hard':
            return 1
    difficulty_var = difficulty()

    is_game_over = False
    if difficulty_var == 0:
        remaining_attempts = 10
    elif difficulty_var == 1:
        remaining_attempts = 5
    while not is_game_over:
        print(f'You have {remaining_attempts} attempts remaining to guess the number')

        def guessing_number(random_number):
            guess_number = int(input('Make a guess: '))
            if guess_number > random_number:
                print('Too high.')
                return 'wrong'
            elif guess_number < random_number:
                print('Too low.')
                return 'wrong'
            else:
                print(f'You got it! The answer was {guess_number}.')
                return 'win'
        guess_number_var = guessing_number(random_number)

        if guess_number_var == 'wrong':
            remaining_attempts -= 1
            if remaining_attempts > 0:
                print('Guess again.')

        if remaining_attempts == 0 or guess_number_var == 'win':
            if remaining_attempts == 0:
                print("You've run out of guesses, you lose.")
            is_game_over = True

guessing_game()






