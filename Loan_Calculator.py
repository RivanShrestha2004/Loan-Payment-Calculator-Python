# loan_calculator_v2.py - Beginner+

def calculate_loan():
    print("=" * 40)
    print("     LOAN PAYMENT CALCULATOR")
    print("=" * 40)
    
    # Get inputs
    principal = float(input("Enter loan amount ($): "))
    annual_rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter loan term (years): "))
    
    # Calculate
    monthly_rate = (annual_rate / 100) / 12
    total_months = years * 12
    
    if monthly_rate == 0:
        monthly_payment = principal / total_months
    else:
        monthly_payment = principal * (monthly_rate * (1 + monthly_rate) ** total_months) / ((1 + monthly_rate) ** total_months - 1)
    
    total_paid = monthly_payment * total_months
    total_interest = total_paid - principal
    
    # Display
    print("-" * 40)
    print(f"Monthly Payment:  ${monthly_payment:,.2f}")
    print(f"Total Paid:       ${total_paid:,.2f}")
    print(f"Total Interest:   ${total_interest:,.2f}")
    print("=" * 40)

while True:
    calculate_loan()
    
    # Ask if user wants to continue
    again = input("\nCalculate another loan? (y/n): ").lower()
    
    if again != 'y':
        print("\nThank you for using the calculator! Goodbye! 👋")
        break
