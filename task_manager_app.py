class TaskManagerApp:
    def __init__(self):
        self.tasks = []

    def addTask(self):

        title = input("Enter Title: ")
        description = input("Enter Description: ")
        task = {
            "title": title,
            "description": description,
            "completed": False
        }

        self.tasks.append(task)
        print(f"task '{task}' added successfully.")

    def viewTasks(self):
         if not self.tasks:
              print("No Tasks Found!") 
              return
         for i, task in enumerate(self.tasks, start=1):
            status = "Completed" if task["completed"] else "Not Completed"
            print(f"{i}. {task['title']} - {task['description']} [{status}]")
            print()   

    def deleteTasks(self):
        self.viewTasks()
        
        try: 
             num = int(input("Enter task number to delete:"))
             if 1 <= num <= len(self.tasks):
                delete = self.tasks.pop(num - 1)
                print(f"task '{delete['title']}' deleted.")
             else:
                print("Invalid task number.")

        except ValueError:
             print("please enter a valid number!!")


    def markDone(self):
         self.viewTasks()

         try:
            num = int(input("Enter task number to mark as done:"))
            if 1 <= num <= len(self.tasks):
                 self.tasks[num-1]["completed"]= True
                 print("Task marked as done.")
            else:
                 print("Invalid task number.")
         except ValueError:
          print("Please enter a valid number!")

if __name__ == "__main__":
            app = TaskManagerApp()
             
            while True:
                 print("==== Task Manager ====")
                 print("1. Add Task")
                 print("2. view Task")
                 print("3. Delete Task")
                 print("4. Mark Task as Completed")
                 print("5. Exit")

                 choice = input("Enter your choice: ")

                 if choice == "1":
                     app.addTask()
                 elif choice == "2":
                     app.viewTasks()
                 elif choice == "3":
                     app.deleteTasks()
                 elif choice == "4":
                     app.markDone()
                 elif choice == "5":
                    print("Exiting Task Manager. GoodBye!")
                    break
                 else:
                     print("Invalid choice. Please try again.")
