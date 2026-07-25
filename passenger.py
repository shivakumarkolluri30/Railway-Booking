from data import bookings

def passenger_list():

    if len(bookings) == 0:
        print("No Bookings Available")

    else:

        print("\nPassenger List")

        for booking in bookings:

            print("-------------------------")
            print("Name :", booking["name"])
            print("Age :", booking["age"])
            print("Train Number :", booking["train_no"])