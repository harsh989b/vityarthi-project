def validate_grade():
    while True:
        try:
            grade = int(input("Enter student grade = "))
            return grade
        except ValueError:
            print("Invalid input! Grade must be a number. Please try again.")
