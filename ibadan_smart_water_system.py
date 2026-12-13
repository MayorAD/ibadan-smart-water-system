while True:
    print("--- IBADAN SMART WATER SYSTEM ---")
    print("1. Check Tank & Pump")
    print("2. Check Water Quality")
    print("3. Calculate Water Bill")
    print("4. Exit")
    print("5. View History")
    choice = input("Enter your Choice (1, 2, 3, 4 or 5): ")


# Tank and Pump Checker Project

    if choice == "1":
        capacity = float(input("Enter your tank capacity in litres (e.g 1000, 2000, 3000): "))
        water_level = float(input("Enter water level in litres: "))
        power = input("is there power? (yes/no): ").lower()

        if water_level > capacity:
            print("Error: Water level cannot be more tahn capacity!")
        elif water_level < capacity * 0.3 and power == "yes":
            print("Tank Low - Start Pump")
        elif water_level < capacity * 0.3 and power == "no":
            print("Tank Low BUT No Power - Wait for Power")
        elif water_level > capacity * 0.9:
            print("Tank FULL - STOP Pump. Prevent Overflow")
        else:
            print("Tank OK - No Action Needed")
        history = open("history.txt", "a")
        history.write(f"Tank: {water_level} / {capacity} litres, Power: {power}\n")
        history.close()


# Water Quality Checker Project----

    elif choice == "2":
        ph = float(input("Enter ph level (0-14): "))
        contaminants = input("Type of contaminant[bacteria, lead, none]: ").lower()

        if "lead" in contaminants:
            print("DANGER: NOT Safe - Lead Found. DO Not Drink")
        elif "bacteria" in contaminants:
            print("WARNING: Boil Water Before Drinking")
        elif ph < 6.5:
            print("Water is Acidic - Not Safe")
        elif ph <= 8.5:
            print("Water is Safe to Drink")
        else:
            print("Water is Alkaline - Treat it")
        
        history = open("history.txt", "a")
        history.write(f"Quality: pH {ph}, Contaminants: {contaminants}\n")
        history.close()


# Water Bill Calculator----

    elif choice == "3":
        litres_used = float(input("Litres used for this month (0-10000): "))

        if litres_used <= 1000:
            total = litres_used * 5
        else:
            total = litres_used * 8
        
        print(f"Your bill is: {total} Naira")
        history = open("history.txt", "a")
        history.write(f"Bill: {litres_used} litres = {total} Naira\n")
        history.close()
        print("saved to history.txt")

        if total > 5000:
            print("you used too much water this month - Save Water")
        else:
            print("Good, you managed water well")

    elif choice == "4":
        print("Thank you for using ibadan Smart Water System. Goodbye!")
        break 

    elif choice == "5":
        print("--- YOUR HISTORY ---")
        history = open("history.txt", "r")
        print(history.read())
        history.close()

    else:
        print("Invalid choice")

