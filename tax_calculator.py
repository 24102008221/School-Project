# Program to compute personal income tax based on 2009 rates

def main():
    # Display the filing status options to the user
    print("Filing Statuses:")
    print("0 - Single")
    print("1 - Married Filing Jointly or Qualified Widow(er)")
    print("2 - Married Filing Separately")
    print("3 - Head of Household")
    
    # [span_0](start_span)Get user input for status and taxable income[span_0](end_span)
    # [span_1](start_span)We use int() for status because it's a whole number 0-3[span_1](end_span)
    status = int(input("Enter the filing status (0, 1, 2, 3): ")) 
    income = float(input("Enter the taxable income: ")) 

    # [span_2](start_span)Tax brackets for 2009 based on the assignment table[span_2](end_span)
    # Each row represents a filing status (0, 1, 2, 3)
    brackets = [
        [8350, 33950, 82250, 171550, 372950],      # Single
        [16700, 67900, 137050, 208850, 372950],    # Married Joint
        [8350, 33950, 68525, 104425, 186475],      # Married Separate
        [11950, 45500, 117450, 190200, 372950]     # Head of Household
    ]
    
    # [span_3](start_span)These are the tax rates for each bracket[span_3](end_span)
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]
    
    # Pick the correct set of brackets based on user's filing status
    current_brackets = brackets[status]
    tax = 0
    
    # [span_4](start_span)Logic to calculate tax progressively[span_4](end_span)
    # This checks which 'bucket' the income falls into
    if income <= current_brackets[0]:
        # Everything is in the 10% bracket
        tax = income * rates[0]
    elif income <= current_brackets[1]:
        # First part at 10%, remainder at 15%
        tax = (current_brackets[0] * rates[0]) + \
              ((income - current_brackets[0]) * rates[1])
    elif income <= current_brackets[2]:
        # First two parts full, remainder at 25%
        tax = (current_brackets[0] * rates[0]) + \
              ((current_brackets[1] - current_brackets[0]) * rates[1]) + \
              ((income - current_brackets[1]) * rates[2])
    elif income <= current_brackets[3]:
        # First three parts full, remainder at 28%
        tax = (current_brackets[0] * rates[0]) + \
              ((current_brackets[1] - current_brackets[0]) * rates[1]) + \
              ((current_brackets[2] - current_brackets[1]) * rates[2]) + \
              ((income - current_brackets[2]) * rates[3])
    elif income <= current_brackets[4]:
        # First four parts full, remainder at 33%
        tax = (current_brackets[0] * rates[0]) + \
              ((current_brackets[1] - current_brackets[0]) * rates[1]) + \
              ((current_brackets[2] - current_brackets[1]) * rates[2]) + \
              ((current_brackets[3] - current_brackets[2]) * rates[3]) + \
              ((income - current_brackets[3]) * rates[4])
    else:
        # Income is in the highest (35%) bracket
        tax = (current_brackets[0] * rates[0]) + \
              ((current_brackets[1] - current_brackets[0]) * rates[1]) + \
              ((current_brackets[2] - current_brackets[1]) * rates[2]) + \
              ((current_brackets[3] - current_brackets[2]) * rates[3]) + \
              ((current_brackets[4] - current_brackets[3]) * rates[4]) + \
              ((income - current_brackets[4]) * rates[5])

    # Print the final result formatted as currency
    print(f"Tax is ${tax:,.2f}")

if __name__ == "__main__":
    main()