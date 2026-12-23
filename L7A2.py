#asking the user to choose a subject
print("1. Maths")
print("2. Science")
#asking the user to enter there choice
choice=int(input("Enter your choice. "))
#amking different outcomes to see wht the user has picked
if choice==1:
    print("Choose your tool: ")
    print("\n1. Calculator")
    print("\n2. Maths textbook")
    tool=int(input("\nEnter your choice number."))
    if tool==1:
        print("You have selected the option calculator to slove sum")
    else:
        print("You have selected the option maths textbook to slove sum") 
elif choice==2:
            print("You have selected the opiton science. ")
            print("1.Test tube")
            print("2.Science textbook")
            tool1=int(input("\nEnter your choice number."))           
            if tool1==1:
                  print("\nYou have selected the option testube. ")
            else:
                  print("\nYou have selected the option science textbook. ")
else:
      print("Wrong choice!!")