Number= int(input("Your Guess: "))
a = 55 
guess = 0

if Number == a:
    print("Well Done!")
    
elif Number <= a:
    print("Go Up!")
elif Number >= a:
    print("Go Down!")   


while a != Number:
    c = float(input("Try Again: "))
    guess+= 1 

    if c == a:
        print("Well Done!")
        print(f"Congratulations! You find it on the {guess+1}. try")
        break
    elif c <= a:
        print("Go Up!")
    
    elif c >= a:
        print("Go Down!") 


