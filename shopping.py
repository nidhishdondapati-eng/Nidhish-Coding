def get_valid_number(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value >= minimum:
                return value
            print(f"Enter a number greater than or equal to {minimum}.")
        except ValueError:
            print("Invalid input. Enter a number.")


bill = get_valid_number("Enter the total shopping bill: $", 0.01)
discount = get_valid_number("Enter discount percentage: ", 0)
while discount > 100:
    print("Discount cannot exceed 100%.")
    discount = get_valid_number("Enter discount percentage: ", 0)

people = int(get_valid_number("Enter number of people: ", 1))

discounted_total = bill * (1 - discount / 100)
amount_per_person = discounted_total / people

print("\n--- SHOPPING BILL ---")
print(f"Original bill: ${bill:.2f}")
print(f"Discount: {discount:.2f}%")
print(f"Discounted total: ${discounted_total:.2f}")
print(f"People: {people}")
print(f"Each person pays: ${amount_per_person:.2f}")
