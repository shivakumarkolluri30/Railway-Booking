from data import trains

def search_train():

    print("\n========== AVAILABLE TRAINS ==========\n")

    for train in trains:

        print("Train Number    :", train["train_no"])
        print("Train Name      :", train["name"])
        print("Source          :", train["source"])
        print("Destination     :", train["destination"])
        print("Available Seats :", train["available_seats"])
        print("Fare            :", train["fare"])
        print("--------------------------------------")