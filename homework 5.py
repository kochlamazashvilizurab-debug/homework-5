#1
number = int(input("შეიყვანეთ რიცხვი: "))

factorial = 1

for i in range(1, number + 1):
    factorial = factorial * i

print("ფაქტორიალი არის:", factorial)

#2

for i in range(1, 10):
    for j in range(1, 10):
        print(i, "*", j, "=", i * j)

#3


payment = 50

print("გადასახდელი თანხა:", payment, "ლარი")

while payment > 0:
    money = int(input("შეიტანეთ 5, 10 ან 20 ლარი: "))

    if money == 5 or money == 10 or money == 20:
        payment = payment - money

        if payment > 0:
            print("დარჩენილია გადასახდელი:", payment, "ლარი")
        else:
            print("გადახდა დასრულებულია.")
            print("თქვენი ხურდაა:", abs(payment), "ლარი")

    else:
        print("არასწორი კუპიურა! შეიტანეთ 5, 10 ან 20 ლარი.")

