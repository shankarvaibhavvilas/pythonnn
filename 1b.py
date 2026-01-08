val = int(input("Enter a value: "))
str_val = str(val)
if str_val == str_val[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# Count digit frequency
for i in range(10):
    count = str_val.count(str(i))
    if count > 0:
        print(i, "appears", count, "times")
