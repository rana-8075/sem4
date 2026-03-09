num = int(input("enter a number:"))
temp = num
sum =0
while temp > 0:
    digit = temp % 10
    sum += digit**3
    temp //= 10
if num == sum:
    print("armstrong number")
else:
    print("Not a armstrong number")