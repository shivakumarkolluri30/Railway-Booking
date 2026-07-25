from trains import search_train
from booking import book_ticket
from cancellation import cancel_ticket
from passenger import passenger_list
from fare import calculate_fare

while True:

    print("\n===== Railway Reservation System =====")
    print("1. Train Search")
    print("2. Ticket Booking")
    print("3. Ticket Cancellation")
    print("4. Passenger List")
    print("5. Fare Calculation")
    print("6. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        search_train()

    elif choice == 2:
        book_ticket()

    elif choice == 3:
        cancel_ticket()

    elif choice == 4:
        passenger_list()

    elif choice == 5:
        calculate_fare()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")