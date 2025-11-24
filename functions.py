def add_student(db, name, grade):
    db[name] = grade
    print(f"Added {name} with grade {grade}")


def update_student(db, name, grade):
    if name in db:
        db[name] = grade
        print(f"Updated {name}'s grade to {grade}")
    else:
        print(f"{name} is not found!")


def delete_student(db, name):
    if name in db:
        del db[name]
        print(f"{name} has been successfully deleted")
    else:
        print(f"{name} is not found!")


def display_all_students(db):
    if db:
        print("\n--- Student Records ---")
        for name, grade in db.items():
            print(f"{name} : {grade}")
    else:
        print("No student found.")


def search_student(db, name):
    if name in db:
        print(f"{name} has grade {db[name]}")
    else:
        print("Student not found")
