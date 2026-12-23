from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation


def read_amount(prompt, allow_zero):
    while True:
        raw = input(prompt).strip()
        try:
            value = Decimal(raw)
        except InvalidOperation:
            print("Please enter a valid number.")
            continue

        # Decimal accepts NaN and Inf, so reject non-finite values explicitly
        if not value.is_finite():
            print("Please enter a finite number.")
            continue

        if allow_zero and value < 0:
            print("Amount cannot be negative.")
            continue
        if not allow_zero and value <= 0:
            print("Amount must be greater than 0.")
            continue

        return value


def get_inputs():
    """Prompt for and validate all commute inputs."""
    while True:
        name = input("Name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    card = read_amount("Card balance: ", allow_zero=True)
    wallet = read_amount("Wallet cash: ", allow_zero=True)
    meal = read_amount("Cost of one meal: ", allow_zero=False)
    travel = read_amount("Cost of one one-way travel: ", allow_zero=False)

    while True:
        raw = input("Number of days: ").strip()
        try:
            days = int(raw)
        except ValueError:
            print("Days must be a whole number.")
            continue
        if days <= 0:
            print("Days must be greater than 0.")
            continue
        break

    while True:
        raw = input("Start date (dd/mm/yyyy): ").strip()
        try:
            start = datetime.strptime(raw, "%d/%m/%Y").date()
            break
        except ValueError:
            print("Enter a valid date in dd/mm/yyyy format.")

    return name, card, wallet, meal, travel, days, start


def format_days(count):
    return "1 full day" if count == 1 else f"{count} full days"


def calculate_commute(card, wallet, meal, travel, days, start):
    """Calculate totals, remaining balances, and end date."""
    daily_total = travel + meal
    total_travel = travel * days
    total_meals = meal * days
    overall_total = total_travel + total_meals
    rem_card = card - total_travel
    rem_wallet = wallet - total_meals
    rem_total = rem_card + rem_wallet
    card_days = int(card // travel)
    wallet_days = int(wallet // meal)
    # start date counts as day 1, so subtract 1 when adding calendar days
    end_date = start + timedelta(days=days - 1)
    return (
        daily_total, total_travel, total_meals, overall_total,
        rem_card, rem_wallet, rem_total, card_days, wallet_days, end_date,
    )


def show_summary(
    name, meal, travel, days, start,
    daily_total, total_travel, total_meals, overall_total,
    rem_card, rem_wallet, rem_total, card_days, wallet_days, end_date,
):
    start_str = start.strftime("%d/%m/%Y")
    end_str = end_date.strftime("%d/%m/%Y")
    print(f"\nCommute summary for {name}")
    print(f"Daily travel cost: {travel:.2f}")
    print(f"Daily meal cost: {meal:.2f}")
    print(f"Daily combined cost: {daily_total:.2f}")
    print(f"Total travel ({days} days): {total_travel:.2f}")
    print(f"Total meals ({days} days): {total_meals:.2f}")
    print(f"Overall total cost ({days} days): {overall_total:.2f}")
    print(f"Remaining card balance: {rem_card:.2f}")
    print(f"Remaining wallet cash: {rem_wallet:.2f}")
    print(f"Total remaining balance: {rem_total:.2f}")
    print(f"Start date: {start_str}")
    print(f"End date: {end_str}")

    if rem_card < 0:
        print(
            f"Card balance is short by {-rem_card:.2f} for travel "
            f"(covers {format_days(card_days)})."
        )
    else:
        print("Card balance is enough for travel.")

    if rem_wallet < 0:
        print(
            f"Wallet cash is short by {-rem_wallet:.2f} for meals "
            f"(covers {format_days(wallet_days)})."
        )
    else:
        print("Wallet cash is enough for meals.")


def main():
    try:
        name, card, wallet, meal, travel, days, start = get_inputs()
    except (KeyboardInterrupt, EOFError):
        print("\nInput cancelled. Exiting.")
        return

    (
        daily_total, total_travel, total_meals, overall_total,
        rem_card, rem_wallet, rem_total, card_days, wallet_days, end_date,
    ) = calculate_commute(card, wallet, meal, travel, days, start)
    show_summary(
        name, meal, travel, days, start,
        daily_total, total_travel, total_meals, overall_total,
        rem_card, rem_wallet, rem_total, card_days, wallet_days, end_date,
    )


if __name__ == "__main__":
    main()
