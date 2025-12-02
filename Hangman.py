import random

def initialize_game():
  global word, wrong_letters_list, number_of_guesses, stage, word_display, guessed_letters
  list_of_words = ["cat", "sheep", "dog", "chicken", "monkey", "elephant", "rabbit", "lizard", "falcon", "snake", "mouse", "donkey", "dolphin", "fish", "rat", "whale", "rhinoceros", "horse", "pig", "cow", "snail", "leopard", "lion", "giraffe", "butterfly", "parrot", "bird"]
  word = random.choice(list_of_words)
  wrong_letters_list = []
  number_of_guesses = 7
  stage = 7
  word_display = ["_" for letter in word]
  guessed_letters = []

def display_status():
  hangman_stages(stage)
  wrong_letters = f"Wrong letters: {', '.join(wrong_letters_list)}"
  print(wrong_letters)
  print(f"Number of guesses: {number_of_guesses}")
  print("\nWord: " + ' '.join(word_display))

def hangman_stages(stage):
    stages = [
            """
              +---+
              |   |
              0   |
             /|\  |
             / \  |
                  |
            =========
            """,
            """
              +---+
              |   |
              0   |
             /|\  |
             /    |
                  |
            =========
            """,
            """
              +---+
              |   |
              0   |
             /|\  |
                  |
                  |
            =========
            """,
            """
              +---+
              |   |
              0   |
             /|   |
                  |
                  |
            =========
            """,
            """
              +---+
              |   |
              0   |
              |   |
                  |
                  |
            =========
            """,
            """
              +---+
              |   |
              0   |
                  |
                  |
                  |
            =========
            """,
            """
              +---+
              |   |
                  |
                  |
                  |
                  |
            =========
            """ ,
            """
              +---+
                  |
                  |
                  |
                  |
                  |
            =========
            """ 
        ]
    if 0 <= stage <= len(stages):
      print(stages[stage])

hangman_stages(7)
print("Welcome to the hangman game. Guess a letter to guess the word. You have 7 guesses.")

play_again = input("Do you want to play a new game? (yes/no) ").lower()
if play_again == "yes":
  initialize_game()
  display_status()
else:
  print("That's too bad, maybe next time!")
  exit()

while True:
  guess = input("\nGuess a letter: ").lower()
  
  if len(guess) != 1:
    print("Enter a single letter.") 
    continue
  elif guess not in "abcdefghijklmnopqrstuvwxyz":
    print("Please choose a letter.")
    continue

  if guess in guessed_letters or guess in wrong_letters_list:
    print("You already guessed this letter, choose another letter.")
    guess = input("\nGuess a letter: ").lower()

  guessed_letters.append(guess)

  if guess not in word:
     wrong_letters_list.append(guess)
     number_of_guesses -= 1
     stage -= 1
     display_status()

  if guess in word:
    for index, letter in enumerate(word):
      if letter == guess:
        word_display[index] = guess
        display_status()
        
  if "_" not in word_display:
    hangman_stages(stage)
    print("\nWord: " + ' '.join(word_display))
    print("Congratulations, you guessed the word! ")
    play_again = input("\nDo you want to play again? yes/no ").lower()
    if play_again == "yes":
      initialize_game()
      display_status()
    if play_again != "no": 
      break

  if number_of_guesses == 0:
    print("Oh no, you lost!")
    print(f"The word was: {word}")
    play_again = input("\nDo you want to play again? ").lower()
    if play_again == "yes":
      initialize_game()
      display_status()
    if play_again == "no": 
      break

  
 

  