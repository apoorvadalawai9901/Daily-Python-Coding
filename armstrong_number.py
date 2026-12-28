number = int(input("Enter a number: "))

temp = number
total = 0
digits = len(str(number))

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == number:
    print(number, "is an Armstrong number")
else:
    print(number, "is not an Armstrong number")