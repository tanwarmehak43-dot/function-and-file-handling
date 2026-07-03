import csv

file_name = "students.csv"

def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, marks])

def show_students():
    with open(file_name, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            grade = "Pass" if int(row[1]) >= 40 else "Fail"
            print(row[0], "-", row[1], "-", grade)

while True:
    print("\n1.Add Student 2.Show Students 3.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        break
