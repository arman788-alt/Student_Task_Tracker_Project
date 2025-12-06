from task import Task
import random
import json

class TaskManager:

   def __init__(self):
        self.tasks = []
        self.file_name = "data.json"
        

   def load_from_file(self):
       try:
          
          with open(self.file_name, "r") as f:
              data = json.load(f)
              for d in data:
                list_object = Task(d["Id"], d["title"], d["description"], d["created_at"])
                self.tasks.append(list_object)

              print("Successfully loaded data from json file")

       except FileNotFoundError:
           print("File Not Found Error!")
       except json.JSONDecodeError:
           print("Json Error!")
           
    

   def save_to_file(self):
        
        data = []

        if not self.tasks:
            print("task list is empty now!\n")
            return

        for task in self.tasks:
            dictt = {
                    "Id":task.Id, 
                     "title":task.title, 
                     "description":task.description, 
                      "created_at":task.created_at
                     }
            data.append(dictt)
        
        try:    
            with open(self.file_name, 'w') as f:
               json.dump(data, f, indent=4)
               print("Task is save into json file successfully!\n")

        except Exception as e:
             print(e)


   def add_task(self,Id, title, description, created_at):

        task_obj = Task(Id, title, description, created_at)
        self.tasks.append(task_obj)
        print("Task added successfully!")
        print()
        

   def view_tasks(self):
        if not self.tasks:
            print("Empty Task List")
            return
        
        for task in self.tasks:
            print(f"Id: {task.Id}, Title: {task.title}, Description: {task.description}, Create_at: {task.created_at}")
        

   def update_task(self, Id, title, description):
        if not self.tasks:
            print("Empty Task List")
            print()
            return
        

        for task in self.tasks:
            if task.Id == Id:
                task.title = title
                task.description = description
                print("Updated Successfully!\n")
                return
        print("Invalid Task Id")
        

        

   def delete_task(self, Id):
        if not self.tasks:
            print("Empty Task List")
            return
        

        for task in self.tasks:
            if task.Id == Id:
                self.tasks.remove(task)
                print("Removed task Successfully!")
                print()
                return
        print("Invalid Task Id")


    
