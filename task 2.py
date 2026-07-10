from datetime import date
import math


# Calculate the value of a natural gas storage contract
def price_contract(
    injection_dates,
    injection_prices,
    withdrawal_dates,
    withdrawal_prices,
    rate,
    storage_cost_rate,
    max_storage_volume,
    injection_withdrawal_cost_rate,
):
    # Track the amount of gas currently stored
    current_volume = 0

    # Track the total cost of purchasing and injecting gas
    total_purchase_cost = 0

    # Track the total revenue from selling gas
    total_sales_revenue = 0

    # Combine and sort all contract dates in chronological order
    all_dates = sorted(set(injection_dates + withdrawal_dates))

    # Process each contract date
    for current_date in all_dates:

        # Handle gas injection
        if current_date in injection_dates:

            # Check if there is enough storage capacity
            if current_volume + rate <= max_storage_volume:

                current_volume += rate

                # Get the purchase price for this injection date
                purchase_price = injection_prices[
                    injection_dates.index(current_date)
                ]

                # Calculate purchase and injection costs
                total_purchase_cost += rate * purchase_price
                total_purchase_cost += (
                    rate * injection_withdrawal_cost_rate
                )

                print(
                    f"Injected {rate:,} cubic feet on "
                    f"{current_date} at ${purchase_price}/cf"
                )

            else:
                print(
                    f"Cannot inject on {current_date}: "
                    "maximum storage capacity reached."
                )

        # Handle gas withdrawal
        elif current_date in withdrawal_dates:

            # Ensure enough gas is available for withdrawal
            if current_volume >= rate:

                current_volume -= rate

                # Get the selling price for this withdrawal date
                selling_price = withdrawal_prices[
                    withdrawal_dates.index(current_date)
                ]

                # Calculate revenue after withdrawal cost
                total_sales_revenue += rate * selling_price
                total_sales_revenue -= (
                    rate * injection_withdrawal_cost_rate
                )

                print(
                    f"Withdrew {rate:,} cubic feet on "
                    f"{current_date} at ${selling_price}/cf"
                )

            else:
                print(
                    f"Cannot withdraw on {current_date}: "
                    "insufficient gas in storage."
                )

    # Calculate how many months the gas remained in storage
    storage_months = math.ceil(
        (max(withdrawal_dates) - min(injection_dates)).days / 30
    )

    # Calculate the total storage cost
    storage_cost = storage_months * storage_cost_rate

    # Calculate the final contract value
    contract_value = (
        total_sales_revenue
        - total_purchase_cost
        - storage_cost
    )

    return contract_value


# Sample injection dates
injection_dates = [
    date(2022, 1, 1),
    date(2022, 2, 1),
    date(2022, 2, 21),
    date(2022, 4, 1),
]

# Gas prices on injection dates
injection_prices = [
    20,
    21,
    20.5,
    22,
]

# Sample withdrawal dates
withdrawal_dates = [
    date(2022, 1, 27),
    date(2022, 2, 15),
    date(2022, 3, 20),
    date(2022, 6, 1),
]

# Gas prices on withdrawal dates
withdrawal_prices = [
    23,
    19,
    21,
    25,
]

# Daily injection or withdrawal rate
rate = 100000

# Monthly storage cost
storage_cost_rate = 10000

# Maximum storage capacity
max_storage_volume = 500000

# Cost per cubic foot for injection and withdrawal
injection_withdrawal_cost_rate = 0.0005

# Calculate the contract value
contract_value = price_contract(
    injection_dates,
    injection_prices,
    withdrawal_dates,
    withdrawal_prices,
    rate,
    storage_cost_rate,
    max_storage_volume,
    injection_withdrawal_cost_rate,
)

# Display the final result
print(f"\nEstimated Contract Value: ${contract_value:,.2f}")