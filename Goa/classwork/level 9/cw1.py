number = int(input("enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
elif number == 0:
    print("Zero")

age = int(input("enter an age: "))
if age >= 18:
    print("You are an adult!")
elif age <= 18:
    print("You are a minor!")

print("enter a grade 0-100")
grade = int(input("enter a grade: "))
if grade >= 90:
    print("A")
elif grade >=80:
    print("B")
elif grade >=70:
    print("C")
elif grade >=60:
    print("D")
elif grade <=59:
    print("F")




