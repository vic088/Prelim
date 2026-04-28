def get_letter_grade(grade):
    if grade >= 100:
        return "A"
    elif grade >= 90:
        return "B"
    elif grade >= 80:
        return "C"
    elif grade >= 75:
        return "D"
    else:
        return "F"


def check_pass_or_failed(grade):
    if grade >= 75:
        return "PASSED"
    else:
        return "FAILED"


def save_student_record(first_name, last_name, grade, letter_grade, status):
    with open('C:\\python\\Grades.txt', 'a') as file:
        file.write(f"Name: {first_name} | Last Name: {last_name} | Grade: {grade} | Letter Grade: {letter_grade} | Status: {status}\n")


while True:
    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    grade = int(input("Enter your Grade: "))


    letter_grade = get_letter_grade(grade)
    status = check_pass_or_failed(grade)


    print("\n***** STUDENT GRADE RESULT *****")
    print(f"Name: {first_name} {last_name}")
    print(f"Grade: {grade}")
    print(f"Letter Grade: {letter_grade}")
    print(f"Status: {status}")


    save_student_record(first_name, last_name, grade, letter_grade, status)
    print("Record Saved Successfully!\n")


    choice = input("Do you want to add Another Student? (yes/no): ").strip().lower()


    if choice == "no":
        print("All Student Records have been saved. Thank You!")
        break
    elif choice == "yes":
        pass
    else:
        print("INVALID INPUT TEXT! Please Type yes or no")


