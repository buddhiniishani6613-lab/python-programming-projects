
name = input("Enter Student Name: ")
st_id = input("Enter Student ID: ")

mark1 = int(input("Enter Subject 1 Marks: "))
mark2 = int(input("Enter Subject 2 Marks: "))
mark3 = int(input("Enter Subject 3 Marks: "))

if (mark1 < 0 or mark1 > 100 or
    mark2 < 0 or mark2 > 100 or
    mark3 < 0 or mark3 > 100):

    print("Invalid marks! Enter marks between 0 and 100.")

else:
    total = mark1 + mark2 + mark3
    average = total / 3

    if average >= 75:
        grade = "A"
    elif average >= 65:
        grade = "B"
    elif average >= 50:
        grade = "C"
    elif average >= 35:
        grade = "S"
    else:
        grade = "F"

    print("\n--- STUDENT RESULT ---")
    print("Student Name:", name)
    print("Student ID:", st_id)
    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)
