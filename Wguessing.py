import random

word_bank = ["python", "java", "kotlin", "javascript"]

word = random.choice(word_bank)

guessedWord = ["_"] *len(word)

attempt = 10

while attempt > 0 :
    print("\nCurrent word: "+ "".join(guessedWord))
    guess = input ("Guess a letter :").lower()
    if guess in word:
        for i in range(len(word)):
            if word[i]==guess:
                guessedWord[i] = guess
            print("Great guess!")
    else:
        attempt -=1
        print("Wrong guess. Attemps left: "+str(attempt))
    if "_" not in guessedWord:
        print("congratulations! you've guessed the word: "+word)
        break
if attempt == 0:
    print("\nYou\'ve run out of attempts. The word was: "+word)