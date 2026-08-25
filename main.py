from estate_tracker.members import register_member, show_members
from estate_tracker.payments import record_payment, show_payment_history
from estate_tracker.storage import load_data, save_data


def main():
    data = load_data()

    while True:
        print("======================================")
        print("      ESTATE UNION DUES TRACKER")
        print("======================================")
        print("1. Register member")
        print("2. View all members")
        print("3. Record payment")
        print("4. View payment history")
        print("5. Exit")
        print("======================================")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter member name: ").strip()
            house_number = input("Enter house number: ").strip()
            phone = input("Enter phone number: ").strip()

            register_member(data, name, house_number, phone)
            save_data(data)

        elif choice == "2":
            show_members(data)

        elif choice == "3":
            member_name = input("Enter member name: ").strip()

            try:
                amount = float(input("Enter payment amount: "))
            except ValueError:
                print("\nPlease enter a valid number for the amount.\n")
                continue

            month = input("Enter payment month: ").strip()

            if record_payment(data, member_name, amount, month):
                save_data(data)

        elif choice == "4":
            member_name = input("Enter member name: ").strip()
            show_payment_history(data, member_name)

        elif choice == "5":
            print("\nThank you. Goodbye!")
            break

        else:
            print("\nInvalid option. Please choose 1 - 5.\n")


if __name__ == "__main__":
    main()
