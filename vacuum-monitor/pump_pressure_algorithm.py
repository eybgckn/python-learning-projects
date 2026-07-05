from time import sleep

VACUUM_LIMITS = (1.0, 50.0)

VAC_DICT = {"VAC_PMP1": 25.197,
            "VAC_PUMP2": 67.11154,
            "VAC_PUMP3": 11.154,
            "VVAC_PUMP4": 0.1548
            }


def sistem_scan(sensors_data, safety_limits):
    ERROR_DEVICE = []

    for dev_name, value in sensors_data:
        if safety_limits[0] <= value <= safety_limits[1]:
            continue
        else:
            ERROR_DEVICE.append(dev_name)

    return ERROR_DEVICE

while True:
    choice = int(input(f"Choose the PROCESS:\n[1]-> ADD NEW DEVICE or UPGRADE DATA\n[2]-> SCAN THE SYSTEM.\n"
    "[3]-> QUIT."))

    if choice == 1:
        new_dev = input("PLEASE ENTER THE NAME OF THE DEVICE:")
        new_p_mbar = float(input("PLEASE ENTER THE PRESSURE (mbar):"))

        VAC_DICT[new_dev] = new_p_mbar
        
        print("Upgrade is DONE. Turning back to MENU :).")

    elif choice == 2:
        error_dev = sistem_scan(VAC_DICT.items(), VACUUM_LIMITS )
        print(f"SCAN COMPLETED:\n ERROR DEV:{error_dev}\n")
        sleep(1)

    elif choice == 3:
        confirm = input("Do you want to QUIT. (Y/N)")
        counter  = 5

        if confirm.upper() == "Y":
            for count in range(counter):
                print(f"SYSTEM SHUTTED DOWN... in {counter} seconds.")
                counter -= 1
                sleep(0.99)

            break

        else:
            print("Shutted Down Cancelled. Turn back to MENU: ")    

