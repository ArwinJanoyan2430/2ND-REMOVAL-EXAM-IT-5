# Task 3 - Numbers (15 points)
#
# The cashier charges for every hour or part of an hour. A 60-minute stay
# costs one hour. A 61-minute stay costs two hours. No discounts apply yet.
#
# Keep the three input lines. The hourly rate starts with PHP, with or
# without a space before the amount, as in PHP 32.50 or PHP20. The stay
# is a positive whole number of minutes. The payment is sufficient.
#
# Example input
# PHP 32.50
# 125
# 100
#
# Expected output
# Duration: 2h 5m
# Hours billed: 3
# Parking fee: 97.50
# Paid: 100.00
# Change: 2.50
#
# 1. Remove PHP and convert the hourly rate to a number.
# 2. Use // and % to express the actual duration as whole hours and
#    leftover minutes. Print both values, even if one of them is zero.
# 3. Round the time UP to a whole number of hours for billing. Do not
#    add another hour when the duration is already an exact hour.
# 4. The parking fee is the hourly rate times the hours billed.
#    Subtract this fee from the payment to get the change.
# 5. Round monetary calculations to two decimals using round(value, 2).
#    Show money with exactly two decimal places, without PHP.
#
# Use input() without prompts. Print exactly five lines.

rate_text = input()
minutes = int(input())
payment = float(input())

# TODO - Write your code below.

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
print(f"Paid: {payment}")
print(f"Change: {payment - parking_fee}")
