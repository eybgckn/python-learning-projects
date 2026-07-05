from time import sleep

TEMPERATURE_LIMIT = (10.00, 50.00) #in C degrees
devices = {
    "TDK_Lambda_PSU": 45.00,
    "CryoPump_Vacuum": 25.00,
     "Quadrupole_Mag": 55.00
    }


while True:
    print("\n--- TEMPERATURE CONTROL UNİT ---")
    print("[1] SCAN SYSTEM (Burst Mode)")
    print("[2] UPDATE DEVICE DATA")
    print("[3] POWEROFF")

    choice = input("Select command (1/2/3):")


    if choice == "1":
        turn_number = 3

        for turn in range(turn_number):
            print(f"\n--- SCAN {turn + 1} Starting ---")
            sleep(0.1)

            for name, value in devices.items():
                if TEMPERATURE_LIMIT[0] <= value <= TEMPERATURE_LIMIT[1]:
                    print(f"{name}:{value} - STABLE")
                    sleep(0.1)

                else:
                    print(f"{name}:{value} - OUT OF LIMITS!")
                    sleep(0.1)

            sleep(3)

    elif choice == "2":

        target_device = input("NAME OF DEVICES WHICH IS UPDATED:")
        new_value = float(input("NEW VALUE:"))

        devices[target_device] = new_value

        print("System Updated. Turning Back to MENU")

    elif choice == "3":
        confirm = input("Do you wanted to poweroff the system (Y/N):")
        counter = 5

        if confirm.upper() == "Y":
                for count in range(counter):
                    print(f"SYSTEM SHUTTED DOWN... in {counter} seconds.  ")
                    counter -= 1
                    sleep(0.95)
                    
                break
        else:
            print("Shutted down CANCELLED.")
