import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Add task
def add_task(tasks):
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    priority = input("Enter priority (High/Medium/Low): ")

    task = {
        "title": title,
        "description": description,
        "priority": priority
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

# Remove task
def remove_task(tasks):
    list_tasks(tasks)
    index = int(input("Enter task number to remove: ")) - 1

    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"❌ Removed: {removed['title']}")
    else:
        print("Invalid choice!")

# List tasks
def list_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks):
        print(f"{i+1}. {task['title']} [{task['priority']}]")
        print(f"   Description: {task['description']}")

# Prioritize tasks (sort)
def prioritize_tasks(tasks):
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    tasks.sort(key=lambda x: priority_order.get(x["priority"], 4))
    print("📌 Tasks prioritized!")

# Recommendation system (basic ML heuristic)
def recommend_tasks(tasks):
    print("\n🔍 Task Recommendations:")

    keywords = {
        "study": ["study", "learn", "exam"],
        "health": ["gym", "exercise", "run"],
        "work": ["project", "meeting", "client"]
    }

    for task in tasks:
        desc = task["description"].lower()

        for category, words in keywords.items():
            if any(word in desc for word in words):
                print(f"👉 '{task['title']}' fits under {category.upper()} tasks")

# Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. List Tasks")
        print("4. Prioritize Tasks")
        print("5. Recommend Tasks")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            remove_task(tasks)
        elif choice == "3":
            list_tasks(tasks)
        elif choice == "4":
            prioritize_tasks(tasks)
        elif choice == "5":
            recommend_tasks(tasks)
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()