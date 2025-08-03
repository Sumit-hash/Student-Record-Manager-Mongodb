from pymongo import MongoClient

client = MongoClient("mongodb://admin:secret@localhost:27017/?authSource=admin")  # Or use MongoDB Atlas URI
db = client["college"]
collection = db["students"]


def add_student(name, roll_no, branch, year):
    student = {"name": name, "roll_no": roll_no, "branch": branch, "year": year}
    collection.insert_one(student)
    print("Student added!")

def view_students():
    for student in collection.find():
        print(student)

def search_student(roll_no):
    student = collection.find_one({"roll_no": roll_no})
    print(student)

def update_student(roll_no, updated_data):
    collection.update_one({"roll_no": roll_no}, {"$set": updated_data})
    print("Student record updated!")

def delete_student(roll_no):
    collection.delete_one({"roll_no": roll_no})
    print("Student deleted!")

while True:
    print("\n1. Add\n2. View\n3. Search\n4. Update\n5. Delete\n6. Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        add_student(input("Name: "), input("Roll No: "), input("Branch: "), input("Year: "))
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student(input("Enter Roll No to search: "))
    elif choice == '4':
        roll = input("Roll No to update: ")
        field = input("Field to update (name/branch/year): ")
        value = input("New value: ")
        update_student(roll, {field: value})
    elif choice == '5':
        delete_student(input("Roll No to delete: "))
    elif choice == '6':
        break
    else:
        print("Invalid choice!")

