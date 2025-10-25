import json

def load_tasks():
    try: 
        with open("tasks.json","r")as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open("tasks.json","w")as f:
        json.dump(tasks,f)


def show_tasks(tasks):
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task['name']} - {'Done' if task['done'] else 'Pending'}")

tasks = load_tasks()

# simple menu
while True:
    print("\n1. Add Task\n2. View Tasks\n3. Mark Done\n4. Delete Task\n5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        name = input("Task name: ")
        tasks.append({"name": name, "done": False})
        save_tasks(tasks)
    elif choice == "2":
        show_tasks(tasks)
    elif choice == "3":
        show_tasks(tasks)
        idx = int(input("Task number to mark done: ")) - 1
        tasks[idx]["done"] = True
        save_tasks(tasks)
    elif choice == "4":
        show_tasks(tasks)
        idx = int(input("Task number to delete: ")) - 1
        tasks.pop(idx)
        save_tasks(tasks)
    elif choice == "5":
        break

