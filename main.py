from Task_Manager import TaskManager
from task import Task
import datetime
import random



task_obj = TaskManager()


task_obj.load_from_file()


def run():
        print("\n\n")
        while(True):
           print("===== Student Task Tracker ===== ")
           print("1. Add New Task")
           print("2. View All Tasks")
           print("3.Update Task")
           print("4.Delete Task")
           print("5.Exit")
           print()


           choice = input("Enter your choice: ")
           print()

           if choice == "1":
                 task_id = random.randint(1,100)
                 title = input("Enter task Title: ")
                 description = input("Enter Task Description: ")
                 created_at = datetime.datetime.now().strftime("%Y-%m-%d %I:%M:%S")
                 task_obj.add_task(task_id, title, description, created_at)
            

           elif choice =="2":
                 task_obj.view_tasks()
                
           elif choice =="3":
                 task_id = int(input("Enter your task Id: "))
                 title = input("Enter task Title: ")
                 description = input("Enter Task Description: ")
                 task_obj.update_task(task_id, title, description)
            

           elif choice =="4":
                 task_id = int(input("Enter your task Id: "))
                 task_obj.delete_task(task_id)

           elif choice =="5":
                 task_obj.save_to_file()
                 print("Task Saving, Existing from program")
                 break
           
           else:
                 print("Invalid choice!")
                 
        


run()


                 




