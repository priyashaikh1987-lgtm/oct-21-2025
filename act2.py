amount = int(input("please enter the amount for withdraw "))
note1 = amount//100
note2 = (amount%100)//50
note3 = ((amount%100)%50)//10
note4 = ((amount%100)%50)//5
print("notes of hundred dollars ",note1)
print("notes of fifty dollars ",note2)
print("notes of ten dollars ",note3)
print("notes of five dollars ",note4)
