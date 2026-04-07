nu=11
user=int(input("Enter a number: "))
def guess_number(user,nu):
 if user==nu:
    print("Congratulations! You guessed the number.")
 elif user<nu:
    print("Too low! Try again.")
 else:    
    print("Too high! Try again.")

while True:
        guess_number(user,nu)# Call the function to check the user's guess
        user=int(input("Enter a number: "))# Ask the user to enter a number again after each guess
        if user==nu:
            print("Congratulations! You guessed the number.")
            break
        