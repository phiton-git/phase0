#inspired :https://www.w3resource.com/projects/python/python-to-do-list-application-project.php

# atribute Task
# judul : nama atau judul tugas.
# deskripsi : informasi singkat mengenai tugas.
# status : status tugas (bernilai Belum selesai atau Selesai).



class ToDoList:
    """Class to handle to-do list operations"""

    def __init__(self):
        # Initialize an empty list to store tasks
        self.tasks = []

    def display_menu(self):
        """Display menu options to the user"""
        print("\n1. Add Task")
        print("2. Edit Task")
        print("3. Delete Task")
        print("4. Exit")

    def add_task(self):
        """Add a new task to the list"""
        task = input("Enter task: ")
        self.tasks.append(task)
        print("Task added successfully.")

    def edit_task(self):
        """Edit an existing task"""
        if self.tasks:
            self.display_tasks()
            try:
                task_index = int(input("Enter task index to edit: ")) - 1
                if 0 <= task_index < len(self.tasks):
                    new_task = input("Enter new task: ")
                    self.tasks[task_index] = new_task
                    print("Task edited successfully.")
                else:
                    print("Invalid index.")
            except ValueError:
                print("Please enter a valid number.")
        else:
            print("No tasks available to edit.")

    def delete_task(self):
        """Delete a task from the list"""
        if self.tasks:
            self.display_tasks()
            try:
                task_index = int(input("Enter task index to delete: ")) - 1
                if 0 <= task_index < len(self.tasks):
                    self.tasks.pop(task_index)
                    print("Task deleted successfully.")
                else:
                    print("Invalid index.")
            except ValueError:
                print("Please enter a valid number.")
        else:
            print("No tasks available to delete.")

    def display_tasks(self):
        """Display all tasks with their indices"""
        for index, task in enumerate(self.tasks):
            print(f"{index + 1}. {task}")

    def run(self):
        """Run the to-do list application"""
        while True:
            self.display_menu()
            choice = input("Select an option: ")

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.edit_task()
            elif choice == '3':
                self.delete_task()
            elif choice == '4':
                print("Exiting the application. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a valid option.")


# Create an instance of the ToDoList class and run the application
todo_list = ToDoList()
todo_list.run()
