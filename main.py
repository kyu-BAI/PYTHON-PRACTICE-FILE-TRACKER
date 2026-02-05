import json
import os

filename = "tasks.json"

# Helper to ensure file exists with a list structure before we start
if not os.path.exists(filename) or os.path.getsize(filename) == 0:
    with open(filename, "w") as file:
        json.dump([], file)

# --- ADD TASK ---
def add():
    while True:
        # Load data inside the loop to get the most up-to-date ID
        with open(filename, "r") as file:
            data = json.load(file)
        
        # Consistent lowercase 'id' logic
        new_id = data[-1]['id'] + 1 if data else 1

        new_task = {
            "id": new_id, 
            "Task": input("Enter Task: "),
            "Status": input("Enter Status of Task: ")
        }

        data.append(new_task)

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print(f"Task Added Successfully with ID: {new_id}")
        
        choice = input("Do you want to add another task? y/n: ").lower()
        if choice == "n":
            print("\nReturning to main menu...")
            break

# --- VIEW TASKS ---
def view():
    with open(filename, "r") as file:
        data = json.load(file)

    if not data:
        print("\nYour task list is currently empty.")
        return

    print("\n--- HERE ARE YOUR TASKS! ---")
    for entry in data:
        # Using .get() prevents crashes if a key is missing
        t_id = entry.get("id", "N/A")
        task = entry.get("Task", "N/A")
        status = entry.get("Status", "N/A")
        print(f"ID: {t_id} | Task: {task} | Status: {status}")

# --- DELETE TASK ---
def delete():
    try:
        target_id = int(input("Enter Id of task you want to delete: "))
        
        with open(filename, "r") as file:
            data = json.load(file)
        
        # Filtering using the ID
        updated_tasks = [t for t in data if t["id"] != target_id]
        
        if len(updated_tasks) == len(data):
            print(f"No task found with ID {target_id}.")
        else:
            with open(filename, "w") as file:
                json.dump(updated_tasks, file, indent=4)
            print(f"Task number {target_id} has been deleted successfully!")
            
    except ValueError:
        print("Invalid input. Please enter a number for the ID.")

# --- MAIN MENU ---
while True:
    print("\n" + "="*20)
    print("1. Add Task")
    print("2. View Saved Tasks")
    print("3. Delete Task")
    print("4. Exit")
    
    choice = input("Enter Action (1-4): ")
    
    if choice == "1":
        add()
    elif choice == "2":
        view()
    elif choice == "3":
        delete()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")