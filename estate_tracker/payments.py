from .logger import log_event


def find_member(data, name):
    for member in data["members"]:
        if member["name"].lower() == name.lower():
            return member

    return None


def record_payment(data, member_name, amount, month):
    member = find_member(data, member_name)

    if member is None:
        print("\nMember not found.\n")
        return False

    for payment in member["payments"]:
        if payment["month"].lower() == month.lower():
            print(
                f"\nPayment for {month} has already been recorded for {member['name']}.\n")
            return False

    payment = {
        "amount": amount,
        "month": month
    }

    member["payments"].append(payment)

    print()
    print("Payment recorded successfully.")
    print(f"Member: {member['name']}")
    print(f"Amount: ₦{amount:,.2f}")
    print(f"Month: {month}")
    print()

    log_event(
        f"Payment recorded: {member['name']}, "
        f"Amount: ₦{amount:,.2f}, Month: {month}"
    )

    return True


def show_payment_history(data, member_name):
    member = find_member(data, member_name)

    if member is None:
        print("\nMember not found.\n")
        return

    print()
    print(f"========== PAYMENT HISTORY: {member['name']} ==========")

    if not member["payments"]:
        print("No payments have been recorded.")
        print()
        return

    total_paid = 0

    for number, payment in enumerate(member["payments"], start=1):
        print(f"{number}. {payment['month']} - ₦{payment['amount']:,.2f}")
        total_paid += payment["amount"]

    print("--------------------------------------")
    print(f"Total Paid: ₦{total_paid:,.2f}")
    print()
