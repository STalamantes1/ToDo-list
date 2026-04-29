# Final Project Starter Template
# Custom To-Do List Manager
# Name:

FILENAME = "tasks.txt"


def load_tasks():
    tasks = []

    # TODO: Open the file and load each line into the tasks list.

    return tasks


def save_tasks(tasks):
    # TODO: Save each task to the file.

    pass


def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        # TODO: Display each task with a number.
        pass


def add_task(tasks):
    # TODO: Ask the user for a task and add it to the list.

    pass


def remove_task(tasks):
    view_tasks(tasks)

    # TODO: Ask for a task number and remove that task.

    pass


def sort_tasks(tasks):
    # TODO: Sort the list alphabetically.

    pass


def show_menu():
    print("\nTo-Do List Manager")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Sort tasks")
    print("5. Save and quit")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            sort_tasks(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Saved. Goodbye!")
            break
        else:
            print("Invalid choice.")


main()