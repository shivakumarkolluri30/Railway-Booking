from data import trains, bookings

def book_ticket():

    train_no = int(input("Enter Train Number : "))
    name = input("Enter Passenger Name : ")
    age = int(input("Enter Passenger Age : "))

    for train in trains:

        if train["train_no"] == train_no:

            if train["available_seats"] > 0:

                train["available_seats"] -= 1

                bookings.append({
                    "train_no": train_no,
                    "name": name,
                    "age": age
                })

                print("Ticket Booked Successfully")
                return

            else:
                print("Seats Not Available")
                return

    print("Invalid Train Number")