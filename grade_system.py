print("Welcome to the Grade System!")
name = input("Please enter your name student: ")
print(f"Hello {name}, please enter your marks to find your grade.")
marks = float(input("Enter your marks: "))
def calculate_grade(marks):
    try:
        marks = float(marks)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return
    if marks >= 0 and marks <= 100:
        print("Your mark is Valid and within the range of 0 to 100.")
        if marks >= 90:
            print("Your grade is A.")
        elif marks >= 80:
            print("Your grade is B.")
        elif marks >= 70:
            print("Your grade is C.")
        elif marks >= 60:
            print("Your grade is D.")
        else:
            print("Your grade is F.")
    else:
        print(f"Invalid input {marks}. Please enter a valid number.")
calculate_grade(marks)
print("Thank you for using the Grade System!")