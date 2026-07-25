from data import trains

def calculate_fare():

    train_no = int(input("Enter Train Number : "))
    passengers = int(input("Enter Number of Passengers : "))

    for train in trains:

        if train["train_no"] == train_no:

            total = train["fare"] * passengers

            print("Total Fare =", total)
            return

    print("Invalid Train Number")