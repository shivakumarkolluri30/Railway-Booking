from data import trains, bookings

def cancel_ticket():

    name = input("Enter Passenger Name : ")

    for booking in bookings:

        if booking["name"].lower() == name.lower():

            train_no = booking["train_no"]

            bookings.remove(booking)

            for train in trains:

                if train["train_no"] == train_no:
                    train["available_seats"] += 1

            print("Ticket Cancelled Successfully")
            return

    print("Booking Not Found")
    print("Booking Not Found")