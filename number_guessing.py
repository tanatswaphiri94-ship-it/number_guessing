correct_password = 6789 
attempts = 0

#asking a user the crrect password until correct

while True:
    guessed = int(input('enter correct password'))
    attempts+=1
    
    if correct_password==guessed:
        break
print(f'completed the correct password in {attempts} attempts')