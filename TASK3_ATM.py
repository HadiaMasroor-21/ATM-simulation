Final_PIN = 112233
attempts = 0

while attempts < 3:
    PIN = int(input("Enter Your PIN : "))
    if PIN == Final_PIN:
        print("PIN is correct")
        break
    else:
        attempts += 1
        print("Incorrect PIN")
           
    if attempts == 3 :
        print("Too many attempts") 
        print("Try again later...")   
        exit()

balance = 1000
        
while True :


            print("---- MENU ----")     
            print("1. Deposit")     
            print("2. Withdraw")     
            print("3. Check Balance")     
            print("4. Exit")     
        
            choice = int(input("Enter your choice: "))
        
        
            if choice == 1:
                deposit = int(input("Enter amount you want to deposit "))
                balance = balance +  deposit 
                print ("Now your current balance is " , balance)
        
        
            elif choice == 2:
                withdraw = int(input("Enter amount you want to withdraw "))
                if withdraw > balance:
                    print("Your balance is insufficient")
                else:
                    balance = balance - withdraw
                    print ("Now your current balance is " , balance)
        
            elif choice == 3:
               print("Your current balance is " , balance)
        
            elif choice == 4:
               print("...EXITING!...")
               print("Goodbye👋")
               break
        
            elif choice != 1 or 2 or 3 or 4 :
               print("Invalid Choice")   