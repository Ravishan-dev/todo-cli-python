def add_task():
    while True:
        name = input("Enter Tittle For Task : ")
        description = input("Enter Description : ")
        date = input("Enter Due Date : ")
        save = input("Do You wanna Continue? (y/n) : ").lower()

        if save == "y":
           task = {"name" : name, "description" : description, "date" : date, "status" : "pending"}
           tasks.append(task)
           print("Task Added")
           break
        else:
            break

def delete_task(tasks):
    while True:
        if len(tasks) <= 0:
            print("You Don't have task to delete")
            break
        else:
            display_tasks(tasks)
            number = input("Please Select a Number of a task to Delete : ")
            try:
                number = int(number)
                if number <= 0 or number > len(tasks):
                    print("Invalid Number")
                else:
                    break
            except:
                print("Invalid Number")

        tasks.pop(number - 1)
        print("Task Deleted")
        break

def display_tasks(tasks):
    if len(tasks) <= 0:
        print("You Don't have Task To Display")
    else:
        for i , task in enumerate(tasks):
            print(1 + 1, "--", task["name"],"|",task["date"])

name = input("What is Your Name ")
print("Hello",name,"Welcome to the to-do app")

def search(tasks):
    search_name = input("Search Through a name : ")
    result = []

    for task in tasks:
        name = task["name"]
        if search_name in name:
            result.append(task)
            print("\n")

    display_tasks(result)

tasks = []

while True:
    print("You Have",len(tasks)," Task To Complete \n" )
    option = input("Please Select one of these to continue add/view/delete or Q to Quit : ").lower()
    if option == "q":
        break
    elif option == "add":
        add_task()
    elif option == "view":
        display_tasks(tasks)
    elif option == "delete":
        delete_task(tasks)
    elif option == "search":
        search(tasks)
    else:
        continue