# Constants
TAX_THRESHOLD = 50000
TAX_RATE = 10


# Extract Function: Calculate tax
def calculate_tax(total):
    if total > TAX_THRESHOLD:
        return total * TAX_RATE / 100
    return 0


# Extract Function: Calculate salary details
def calculate_salary(name, hours, rate):
    total = hours * rate
    tax = calculate_tax(total)
    net_salary = total - tax

    print(name, hours, rate, total, tax, net_salary)


# Main program
calculate_salary("Ali", 4, 15000)
calculate_salary("Sara", 3, 18000)
calculate_salary("Omar", 2, 12000)