import random
from colorama import Fore, Back, Style, init

#rock paper scissors
def to_win(player, computer):
  if player == 'rock' and computer == 'scissors':
    print("Rock smashes scissors! You win!")

  elif player == 'paper' and computer == 'rock':
    print("Paper covers rock! You win!")

  elif player == 'scissors' and computer == 'paper':
    print("Scissors cuts paper! You win!")

def game(player, computer):
  if player == computer:
    print(f"Both players selected {player}. It's a tie!")
  elif player == 'rock' and computer == 'paper':
    print("Paper beats rock! You lose.")
  elif player == 'paper' and computer == 'scissors':
    print("Scissors cuts paper! You lose.")
  elif player == 'scissors' and computer == 'rock':
    print("Rock smashes scissors! You lose.")
  elif player == 'rock' and computer == 'scissors':
    print("Rock smashes scissors! You win!")
  elif player == 'paper' and computer == 'rock':
    print("Paper covers rock! You win!")
  elif player == 'scissors' and computer == 'paper':
    print("Scissors cuts paper! You win!")

#hangman
def hangman():
    print("\nWelcome to Hangman! Guess the secret word!")

    words = ["winter break", "cornfield", "cheddar cheese", "ornithology", "genetics", "tennis ball"]
    word = random.choice(words)
    guessed = []
    attempts = 6

    while attempts > 0:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter
            else:
                display += "_"
        print("Word:", display)

        if "_" not in display:
            print("You guessed it! The word was:", word)
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed:
            print("You already guessed that letter.")
        elif guess in word:
            guessed.append(guess)
            print("Nice guess!")
        else:
            attempts -= 1
            guessed.append(guess)
            print(f"Wrong! You have {attempts} attempts left.")

    if attempts == 0:
        print("You’re out of tries! The word was:", word)

#Creating word database

f = open('words.txt', 'r')
content = f.read()
#making txt file into a list
content_list = content.replace("\n", " ").split(",")
f.close()
#making the word database (splitting the list)
content_list = content_list[0].split(" ")
l = []

#choosing a word from a random list
actual_word = content_list[random.randint(0,len(content_list) - 1)]

#most of the actual code: checking the 2 words through indices
def check(user_word, actual_word):
    user_word_list = [i for i in user_word]
    actual_word_list = [f for f in actual_word]
    if user_word == actual_word:
        return "Good job you got it!"
    else:
        for i in range(len(user_word_list)):
            for f in actual_word_list:
                if user_word_list[i] == actual_word_list[i]: #will become green text: letters in right spot
                    l.append('1' + user_word_list[i])
                    break
                elif user_word_list[i] in actual_word_list: # will become yellow text: letters in the word
                    l.append('2' + user_word_list[i])
                    break
                else:
                    l.append(user_word_list[i]) #gray text: letters not in the word
                    break
# ansi escape codes taken from wikipedia: https://en.wikipedia.org/wiki/ANSI_escape_code
def color(user_let):
    if user_let[0] == '1': #green text
        output = "\33[92m" + user_let[1] + "\33[0m"
        return output
    elif user_let[0] == '2': #yellow text
        output = "\33[93m" + user_let[1] + "\33[0m"
        return output
    else:
        output = user_let #normal text
        return output


def wordle():
    # setting up count so the user only gets 5 tries
    count = 1
    print("Welcome to WORDLE! You get 5 guesses.")
    print("_ _ _ _ _")
    print("Enter your guesses here")
    while count <= 5:
        user_input = input()
        #output: checking whether user got the word or not
        if len(user_input) == 5:
            global l
            l = []
            x = check(user_input, actual_word)
            if x == "Good job you got it!": #won!
                print("\33[92m" + actual_word[0] + ' ' + actual_word[1] + ' ' + actual_word[2] + ' ' + actual_word[3] + ' ' + actual_word[4] + "\33[0m")
                print(x)
                break
            else: #did not win; actually making the letters have color
                q = color(l[0])
                k = color(l[1])
                u = color(l[2])
                s = color(l[3])
                e = color(l[4])

            print(q + ' ' + k + ' ' + u + ' ' + s + ' ' + e)
            count += 1
            # l = []

        #error messages if the user entered a word that's too long/short
        elif len(user_input) > 5:
            print('Word too long, try again')
        else:
            print('Word too short, try again')

        #output if user loses
        if count > 5:
            print("Sorry, you didn't get the word. The word was: " + actual_word)

if __name__ == "__main__":
    print("Welcome to this chatbox!")

    name = input("What is your name?")
    age = int(input("How old are you?"))

    print(f"\nNice to meet you, {name}! Let's have some fun!")
    print("\nOptions:")
    print("1. Tell me happy birthday")
    print("2. Hangman")
    print("3. Wordle")
    print("4. Rock Paper Scissors")

    menu = int(input("How can I help you today?"))

    if menu == 1:
        print(f"Happy birthday {name}. I hope your {age}th birthday is the best one yet!")

    elif menu == 2:
        hangman()

    elif menu == 3:
        wordle()

    elif menu == 4:
        options = ['rock', 'paper', 'scissors']
        player = input("Enter a choice (rock, paper, scissors): ")
        computer = random.choice(options)
        game(player, computer)