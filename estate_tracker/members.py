from .logger import log_event


def display_member(member):
    print()
    print("┌" + "─" * 31 + "┐")
    print("│       MEMBER INFORMATION      │")
    print("│" + " " * 31 + "│")
    print(f"│ Name:          {member['name']:<15} │")
    print(f"│ House Number:  {str(member['house_number']):<15} │")
    print(f"│ Phone Number:  {member['phone']:<15} │")
    print("└" + "─" * 31 + "┘")
    print()


def register_member(data, name, house_number, phone):
    for member in data["members"]:
        if member["name"].lower() == name.lower():
            print("A member with that name already exists.")
            return False

    member = {
        "name": name,
        "house_number": house_number,
        "phone": phone,
        "payments": []
    }

    data["members"].append(member)

    display_member(member)

    log_event(
        f"Registered member: {name}, House Number: {house_number}, Phone: {phone}"
    )

    return True


def show_members(data):
    if not data["members"]:
        print("\nNo members have been registered yet.\n")
        return

    print("\n========== ALL MEMBERS ==========\n")

    for number, member in enumerate(data["members"], start=1):
        print(f"{number}. {member['name']}")
        print(f"   House Number: {member['house_number']}")
        print(f"   Phone: {member['phone']}")
        print()
