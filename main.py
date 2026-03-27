import json

def add_task():
    while True:
        name = input("Enter Tittle : ")
        description = input("Enter Description : ")
        date = input("Enter Due Date : ")
        save = input("Do you wanna Continue (y/n) ").lower()

        if save == "y":
            task = {"name": name, "description" : description, "date" : date}
            return task
        else:
            break

def delete_task(tasks):
    while True:
        if len(tasks) <= 0:
            print("You Don't have task to delete")
            break
        else:
            print("")
            display_tasks(tasks)
            print("")
            number = input("Please Select a Number of a task to Delete : ")
            try:
                number = int(number)
                if number <= 0 or number > len(tasks):
                    print("Invalid Number")
                    continue
                tasks.pop(number - 1)
                print("Task Deleted")
                return
            except:
                print("Invalid Number")

def display_tasks(tasks):
    if len(tasks) <= 0:
        print("You Don't have Task To Display")
    else:
        for i , task in enumerate(tasks):
            print(i + 1, "--", task["name"],"|",task["date"])

def search(tasks):
    search_name = input("Search Through a name : ")
    result = []

    for task in tasks:
        name = task["name"]
        if search_name in name:
            result.append(task)
            print("\n")

    display_tasks(result)

def save_task():
    with open("task.json", "w") as f:
        json.dump({"task" : tasks},f)

name = input("What is Your Name ")
print("Hello",name,"Welcome to the to-do app")

with open("task.json", "r") as f:
    tasks = json.load(f)["task"]

while True:
    print("You Have",len(tasks)," Task To Complete \n" )
    option = input("Please Select one of these to continue add/view/delete/search/save or Q to Quit : ").lower()
    if option == "q":
        break
    elif option == "add":
        task = add_task()
        tasks.append(task)
    elif option == "view":
        display_tasks(tasks)
    elif option == "delete":
        delete_task(tasks)
        save_task()
    elif option == "search":
        search(tasks)
    else:
        continue

save_task()