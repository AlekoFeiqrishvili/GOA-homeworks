weekdays = int(input("enter a number 1-7: "))
if weekdays > 7:
    print("invalid")
elif weekdays < 1:
    print("invalid")
elif weekdays == 1:
    print("monday")
elif weekdays == 2:
    print("tuesday")
elif weekdays == 3:
    print("wednesday")
elif weekdays == 4:
    print("thursday")
elif weekdays == 5:
    print("friday")
elif weekdays == 6:
    print("saturday")
elif weekdays == 7:
    print("sunday")

price = int(input("enter a price: "))
if price > 500:
    print("the discount is 20%")
elif price >= 200:
    print("the discount is 10%")
elif price < 200:
    print("there is no discount")

number = int(input("enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")






