import sys

def main():
    MAX_MONTHS = 100

    # Parallel lists tracking monthly records
    monthly_deposits = []
    monthly_withdrawals = []
    monthly_interest = []
    closing_balances = []

    # Accumulators for final calculations
    total_deposits = 0.0
    total_withdrawals = 0.0
    total_interest_earned = 0.0
    final_savings_balance = 0.0

    annual_interest_rate = float(input(
        "Enter the annual interest rate as a decimal (e.g., 0.05 for 5%): "))

    starting_balance = float(input(
        "Enter the starting balance of your account: $"))

    if starting_balance < 0:
        print("Error: Starting balance cannot be negative.")
        sys.exit(1)

    number_of_months = int(input(
        "Enter the number of months that your bank account has been open: "))

    if number_of_months < 1 or number_of_months > MAX_MONTHS:
        print(f"Error: Number of months must be between 1 and {MAX_MONTHS}.")
        sys.exit(1)

    current_balance = starting_balance

    # Populate the monthly records
    for i in range(number_of_months):
        deposit = float(input(
            f"Enter the amount deposited during month {i + 1}: $"))
        monthly_deposits.append(deposit)

        withdrawal = float(input(
            f"Enter the amount withdrawn during month {i + 1}: $"))
        monthly_withdrawals.append(withdrawal)

        current_balance = current_balance + deposit - withdrawal

        if current_balance < 0:
            print("Error: The account balance became negative.")
            sys.exit(1)

        interest = current_balance * (annual_interest_rate / 12.0)
        monthly_interest.append(interest)

        current_balance += interest
        closing_balances.append(current_balance)

    # Append loyalty bonus record
    print("\n--- Applying Account Loyalty Bonus Item ---")

    monthly_deposits.append(50.00)
    monthly_withdrawals.append(0.00)
    monthly_interest.append(0.00)

    current_balance += 50.00
    closing_balances.append(current_balance)

    # Calculate totals from the lists
    for i in range(len(closing_balances)):
        total_deposits += monthly_deposits[i]
        total_withdrawals += monthly_withdrawals[i]
        total_interest_earned += monthly_interest[i]

    final_savings_balance = closing_balances[-1]

    # Display transaction history
    print("\n========================================================")
    print("TRANSACTION HISTORY LOG")
    print("========================================================")

    print(f"{'Month':<7}{'Deposit':<15}{'Withdrawal':<15}"
          f"{'Interest':<15}{'Balance':<15}")

    for i in range(len(closing_balances)):
        print(f"{i + 1:<7}"
              f"${monthly_deposits[i]:>11.2f}   "
              f"${monthly_withdrawals[i]:>11.2f}   "
              f"${monthly_interest[i]:>11.2f}   "
              f"${closing_balances[i]:>11.2f}")

    print("--------------------------------------------------------")

    print(f"{'The final savings account balance is:':<46}"
          f"${final_savings_balance:>12.2f}")

    print(f"{'The total amount you have deposited is:':<46}"
          f"${total_deposits:>12.2f}")

    print(f"{'The total amount you have withdrawn is:':<46}"
          f"${total_withdrawals:>12.2f}")

    print(f"{'The total amount of interest earned is:':<46}"
          f"${total_interest_earned:>12.2f}")


if __name__ == "__main__":
    main()
