import csv
import os

file_name = "books.csv"

def add_book():
    title = input("Enter book name: ")
    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([title])
    print("Book added!")

def view_books():
    if not os.path.exists(file_name):
        print("No books found.")
        return
    with open(file_name, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row[0])

def search_book():
    name = input("Enter book to search: ")
    with open(file_name, "r") as file:
        reader = csv.reader(file)
        found = False
        for row in reader:
            if row[0] == name:
                found = True
                print("Book found!")
        if not found:
            print("Book not found.")

while True:
    print("\n1.Add Book 2.View Books 3.Search Book 4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        break