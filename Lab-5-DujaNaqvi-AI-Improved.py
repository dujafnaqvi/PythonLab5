import sys
import math


def main():
    MAX_MONTHS = 100
    LOYALTY_BONUS = 50.00
    MONTHS_PER_YEAR = 12

    # Initialize parallel lists
    monthly_deposits = []
    monthly_withdrawals = []
    monthly_interest = []
    closing_balances = []

    # Initialize accumulators
    total_deposits = 0.0
    total_withdrawals = 0.0
    total_interest_earned = 0.0
    final_savings_balance = 0.0

    # Validate annual interest rate
    while True:
        try:
            annual_interest_rate = float(input(
                "Enter the annual interest rate as a decimal "
                "(e.g., 0.05 for 5%): "))

            if annual_interest_rate >= 0 and math.isfinite(annual_interest_rate):
                break

            print("Invalid input. Enter a nonnegative decimal rate.")

        except ValueError:
            print("Invalid input. Enter a valid decimal rate.")

    # Validate starting balance
    while True:
        try:
            starting_balance = float(input(
                "Enter the starting balance of your account: $"))

            if starting_balance < 0:
                print("Error: Starting balance cannot be negative.")
                sys.exit(1)

            if math.isfinite(starting_balance):
                break

            print("Invalid input. Enter a finite balance.")

        except ValueError:
            print("Invalid input. Enter a valid balance.")

    # Validate number of months
    while True:
        try:
            number_of_months = int(input(
                "Enter the number of months that your bank account "
                "has been open: "))

            if 1 <= number_of_months <= MAX_MONTHS:
                break

            print(f"Invalid input. Enter a number from 1 to {MAX_MONTHS}.")

        except ValueError:
            print("Invalid input. Enter a whole number.")

    current_balance = starting_balance

    # Store each month's information in synchronized lists
    for i in range(number_of_months):

        # Validate monthly deposit
        while True:
            try:
                deposit = float(input(
                    f"Enter the amount deposited during month {i + 1}: $"))

                if deposit >= 0 and math.isfinite(deposit):
                    break

                print("Invalid input. Enter a nonnegative deposit.")

            except ValueError:
                print("Invalid input. Enter a valid deposit.")

        # Validate monthly withdrawal
        while True:
            try:
                withdrawal = float(input(
                    f"Enter the amount withdrawn during month {i + 1}: $"))

                if withdrawal >= 0 and math.isfinite(withdrawal):
                    break

                print("Invalid input. Enter a nonnegative withdrawal.")

            except ValueError:
                print("Invalid input. Enter a valid withdrawal.")

        balance_after_transactions = (
            current_balance + deposit - withdrawal
        )

        if balance_after_transactions < 0:
            print("Error: The withdrawal would make the account balance negative.")
            sys.exit(1)

        # Calculate monthly interest
        interest = balance_after_transactions * (
            annual_interest_rate / MONTHS_PER_YEAR
        )

        current_balance = balance_after_transactions + interest

        # Append monthly information to parallel lists
        monthly_deposits.append(deposit)
        monthly_withdrawals.append(withdrawal)
        monthly_interest.append(interest)
        closing_balances.append(current_balance)

    # Append loyalty bonus record
    print("\n--- Applying Account Loyalty Bonus Item ---")

    monthly_deposits.append(LOYALTY_BONUS)
    monthly_withdrawals.append(0.00)
    monthly_interest.append(0.00)

    current_balance += LOYALTY_BONUS
    closing_balances.append(current_balance)

    # Process the completed lists
    for deposit, withdrawal, interest in zip(
            monthly_deposits, monthly_withdrawals, monthly_interest):

        total_deposits += deposit
        total_withdrawals += withdrawal
        total_interest_earned += interest

    final_savings_balance = closing_balances[-1]

    # Display the transaction ledger
    print("\n============================================================")
    print("TRANSACTION HISTORY LOG")
    print("============================================================")

    print(f"{'Month':<8}{'Deposit':<14}{'Withdrawal':<14}"
          f"{'Interest':<14}{'Balance':<14}")

    for i, (deposit, withdrawal, interest, balance) in enumerate(
            zip(monthly_deposits, monthly_withdrawals,
                monthly_interest, closing_balances), start=1):

        print(f"{i:<8}"
              f"${deposit:>10.2f}   "
              f"${withdrawal:>10.2f}   "
              f"${interest:>10.2f}   "
              f"${balance:>10.2f}")

    print("------------------------------------------------------------")

    print(f"{'The final savings account balance is:':<47}"
          f"${final_savings_balance:>12.2f}")

    print(f"{'The total amount you have deposited is:':<47}"
          f"${total_deposits:>12.2f}")

    print(f"{'The total amount you have withdrawn is:':<47}"
          f"${total_withdrawals:>12.2f}")

    print(f"{'The total amount of interest earned is:':<47}"
          f"${total_interest_earned:>12.2f}")


if __name__ == "__main__":
    main()
