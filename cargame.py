def run_car_game():
    started = False
    fuel = 100

    print("Welcome to the Car Simulator! Type 'help' to see commands.")

    while True:
        command = input("> ").strip().lower()

        if command == "start":
            if started:
                print("Car is already started!!")
            elif fuel <= 0:
                print("Out of fuel! Type 'refuel' before starting.")
            else:
                started = True
                print("Car started... Vroom!")

        elif command == "stop":
            if not started:
                print("Car is already stopped!!")
            else:
                started = False
                print("Car stopped.")

        elif command == "drive":
            if not started:
                print("You need to start the car first!")
            elif fuel <= 0:
                started = False
                print("Car ran out of fuel and stopped! Type 'refuel'.")
            else:
                fuel -= 20
                print(f"Driving... Fuel remaining: {fuel}%")
                if fuel == 0:
                    started = False
                    print("Fuel empty! Engine shut off.")

        elif command == "refuel":
            if started:
                print("Turn off the car ('stop') before refueling!")
            elif fuel == 100:
                print("Fuel tank is already full (100%).")
            else:
                fuel = 100
                print("Car refueled to 100%!")

        elif command == "status":
            state = "Running" if started else "Stopped"
            print(f"Engine: {state} | Fuel: {fuel}%")

        elif command == "help":
            print(
                "\nAvailable Commands:\n"
                "  start  - Start the car\n"
                "  stop   - Stop the car\n"
                "  drive  - Drive the car (uses 20% fuel)\n"
                "  refuel - Refill the tank to 100%\n"
                "  status - Check engine and fuel level\n"
                "  quit   - Exit the game\n"
            )

        elif command == "quit":
            print("Exiting game. Goodbye!")
            break

        else:
            print("Sorry, I don't understand that. Type 'help' for options.")


if __name__ == "__main__":
    run_car_game()
