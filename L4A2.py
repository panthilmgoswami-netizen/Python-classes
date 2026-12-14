#asking the user to enter the amount of money
Amount=int(input("Enter the amount of money: "))

rupees_1= Amount//100
rupees_2= (Amount%100)//50
rupees_3= ((Amount%100)%50)//10
print("Total 100 rupees note required: ", rupees_1)
print("Total 50 rupees note required: ", rupees_2)
print("Total 10 rupees note required: ", rupees_3)

