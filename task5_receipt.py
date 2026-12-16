# Task 5 - Put it all together (15 points)
#
# Create an exit receipt for one driver. Use your work from Tasks 2 to 4.
# Keep the seven input lines. Quotes in the example only show spaces.
#
# Example input, one value per line
# "  jessa "
# " FLORES "
# " klt-4815 "
# PHP 32.50
# 125
# student
# 100
#
# Expected output
# Driver: Jessa Flores
# Plate: KLT4815
# Duration: 2h 5m
# Hours billed: 3
# Parking fee: 97.50
# Discount: 19.50
# Amount due: 78.00
# Paid: 100.00
# Change: 22.00
#
# 1. Format the driver's name and plate as in Task 2. Omit the location
#    and ticket code on this receipt.
# 2. Show the actual duration and compute the fee for all hours started
#    using Task 3. Every stay lasts at least one minute.
# 3. Apply the permit discount and the 40-peso limit from Task 4.
# 4. Print the amount due and the actual payment, even for a short payment.
# 5. If payment covers the amount due, print the change. Exact payment
#    gives "Change: 0.00". Otherwise, print the amount still owed as the
#    last line. For a payment of 75 in the example, the last two lines are
#    Paid: 75.00
#    Balance due: 3.00
#
# Round each money calculation to two decimals and display money with
# exactly two decimals. Keep input() free of prompts. Print nine lines.

first_name = input()
last_name = input()
plate = input()
rate_text = input()
minutes = int(input())
permit = input()
payment = float(input())

# TODO - Write your code below.
clean_first_name = first_name.strip()
clean_last_name = last_name.strip()
clean_plate = plate.strip()


print(f"Driver: {clean_first_name.title()} {clean_last_name.title()}")
print(f"Plate: {clean_plate.upper().replace("-", "")}")
print(f"Ticket: {clean_first_name[0].upper()}{clean_last_name[0].upper()}-{clean_plate[-3:]}")

removePHP = rate_text.upper().replace("PHP", "").strip()
rate = float(removePHP)

hour = minutes // 60
mins = minutes % 60
hour_billed = round(hour, 2)

if mins != 0:
    hour_billed += 1

parking_fee = rate * (hour_billed)

print(f"Duration: {hour}h {mins}m")
print(f"Hours billed: {hour_billed}")
print(f"Parking fee: {parking_fee}")


if permit == 'faculty':
    discountPercent = parking_fee * 0.30

    if discountPercent > 40:
        disc = 40
        amountDue = parking_fee - disc
        print(f"Discount: {disc}")
        print(f"Amount due: {amountDue}")
        if payment >= amountDue:
            print(f"Paid: {payment}")
            print(f"Change: {payment - amountDue}")
        else:
            print("Insufficient Payment")
    else:
        amountDue = parking_fee - discountPercent
        print(f"Discount: {discountPercent}")
        print(f"Amount due: {amountDue}")
        if payment >= amountDue:
            print(f"Paid: {payment}")
            print(f"Change: {payment - amountDue}")
        else:
            print("Insufficient Payment")
    
elif permit == 'student':
    discountPercent = parking_fee * 0.20
    if discountPercent > 40:
        disc = 40
        amountDue = parking_fee - disc
        print(f"Discount: {disc}")
        print(f"Amount due: {amountDue}")
        if payment >= amountDue:
            print(f"Paid: {payment}")
            print(f"Change: {payment - amountDue}")
        else:
            print("Insufficient Payment")
    else:
        amountDue = parking_fee - discountPercent
        print(f"Discount: {discountPercent}")
        print(f"Amount due: {amountDue}")
        if payment >= amountDue:
            print(f"Paid: {payment}")
            print(f"Change: {payment - amountDue}")
        else:
            print("Insufficient Payment")
else:
    print(f"Discount: 0")
    print(f"Amount due: {parking_fee}")
    if payment >= parking_fee:
            print(f"Paid: {payment}")
            print(f"Change: {payment - amountDue}")
    else:
        print("Insufficient Payment")
