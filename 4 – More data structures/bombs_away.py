guessed = ()

keep_loop = False

while keep_loop == False:
    guess = input("Guess: ")
    guess_len = len(guess)
    if guess == " " or guess_len < 2:
        break
    elif guess in guessed:
        print("You've chosen that square already")
    else:
        print("Hit", guess)
        guessed = guessed + (guess,)






































































































# guessed = ()
# guess = str(input("Guess: "))

# correct_guess = ()
# all_guess = False





























# for guess in guess:
#     print("Hit", guess)
#     guessed = guessed + (guess,)        
        
#     if guess in guessed :
#         print("You've chosen that square already")
#     else:
#        continue
        
          