money = int(input("How much money are you carrying? "))

if money >= 1000:
    print("You are rich")
else:
    print("You are poor")
    answer = input("Do you need money? ")

    if answer.strip().lower() == "yes":
        print("Then find a job ;)")
    else:
        print("also you need to find a job ;)")
    answer = input(" Do you have a job? ")
    if answer.strip().lower() == "yes":
        print("Great! You need to diversify your income sources")
    else:
        print( " Keep looking! " + "you will find one :) " )
