
students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        students.append({"name": name, "age": age})
        print("Student added successfully!")

    elif choice == "2":
        for student in students:
            print("Name:", student["name"], "| Age:", student["age"])

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
        
        