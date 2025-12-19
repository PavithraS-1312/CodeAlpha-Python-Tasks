import random

words = ['apple', 'banana', 'orange', 'grapes', 'guava']
play_again="y"

while play_again in ["y", "yes"]:
    secret_word=random.choice(words)
    attempts=6
    guessed_letters=[]
    won=False

    while attempts>0:

        guess=input("Guess a letter: ")
        guess=guess.lower()

        if len(guess)!=1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("Letter was already guessed.")
            continue

        guessed_letters.append(guess)

        display_word=""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word+=letter+" "
            else:
                display_word+="_ "


        if guess not in secret_word:
            print("Wrong guess.")
            attempts-=1
        print(display_word)

        print("Attempts left:",attempts)

        if "_" not in display_word:
            print("Congratulations! You have won the game!")
            won=True
            break

    if won==False:   
        print("You have lost the game.")
        print("The correct word is:",secret_word)

    play_again=input("Want to play again? :").lower()    

