
print("======================================")
print("   STUDENT GRADE AND RESULT SYSTEM")
print("======================================")

while True:

    name = input("\nEnter Student Name: ")
    
    subjects = int(input("Enter Number of Subjects: "))

    total_marks = 0
    pass_status = True

    for i in range(1, subjects + 1):

        print("\nSubject", i)

        while True:
            marks = float(input("Enter Marks (0-100): "))

            if marks >= 0 and marks <= 100:
                break
            else:
                print("Invalid Marks! Enter marks between 0 and 100.")

        total_marks = total_marks + marks

        # Subject-wise pass criteria
        if marks < 35:
            pass_status = False

    # Calculate percentage
    percentage = total_marks / subjects

    # Determine grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    elif percentage >= 35:
        grade = "E"
    else:
        grade = "F"

    # Display student result
    print("\n======================================")
    print("          STUDENT RESULT")
    print("======================================")

    print("Student Name :", name)
    print("Total Marks  :", total_marks, "/", subjects * 100)
    print("Percentage   :", round(percentage, 2), "%")
    print("Grade        :", grade)

    if pass_status:
        print("Final Result : PASS")
    else:
        print("Final Result : FAIL")
        print("Reason: Failed in one or more subjects.")

    print("======================================")

    # Calculate another student's result
    choice = input("\nDo you want to calculate another student's result? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank you for using Student Grade System!")
        break
