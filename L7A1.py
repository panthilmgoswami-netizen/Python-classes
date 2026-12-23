#asking if the student has medical cause or not and storing it in a variable
medical_cause=input("Do you have a medical cause? Y/N: ").strip().upper()
#checking if the user has a medical cause or not using nested conditional statement
if medical_cause=="Y":
    print("You re eligible for the exam. ")
else:
    atendence=int(input("\nEnter your atendence: "))
    if atendence>=75:
        print("You are elegible for the exam.")
    else:
        print("You are not elegible for your exam. ")


    