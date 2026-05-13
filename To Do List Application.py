message="""\n1- Add task to list
2- Mark task as complete
3- Delete task
4- Edit Task
5- View tasks
6- Quit"""

class Taskfile:

    @staticmethod
    def save_tasks(tasks):

        with open("tasks.txt", "w") as file:
            file.write("task | completed\n")
            for task in tasks:
                file.write(f"{task['task']} | {task['completed']}\n")


    @staticmethod
    def load_tasks():
        tasks = []
        try:

            with open("tasks.txt", "r") as file:
                next(file,None)
                for line in file:
                    task, complete = line.strip().split(" | ")
                    tasks.append({
                        "task": task,
                        "completed": complete == "True"
                    })

        except FileNotFoundError:
            pass

        return tasks  
    
tasks=Taskfile.load_tasks()

class ToDolist(Taskfile):
  
  @staticmethod
  def add_task():
        
        task= input("Enter your task : ").strip()
        
        if not task:
            print("Task cannot be empty.")
            return
        
        task_inform ={"task":task,"completed":False}
        tasks.append(task_inform)       
        Taskfile.save_tasks(tasks)
        print("Task added successfully. ✅")
  
  
  @staticmethod
  def mark_task_complete():

    incomplete_tasks = [task for task in tasks if  not task["completed"]] 

    if  not incomplete_tasks:
        print("No incomplete tasks found.")
        return
    
    for i , task in enumerate(incomplete_tasks,start=1):
        print(f"{i} - {task['task']}")

    
    try:
            
        task_num =int(input("choose the task to  be completed: "))
    
        if task_num <1 or task_num>len(incomplete_tasks):
            print("Invalid task number.")
            return
        
        incomplete_tasks[task_num-1]["completed"]=True
        print("task marked completed. ✅")

    except ValueError:
        print(" invalid input ,please enter a number") 

    Taskfile.save_tasks(tasks)       


  @staticmethod 
  def view_task():
    
    if not tasks:
        print("No tasks to show")
        return  
    
    for j , task in enumerate(tasks,start=1):
        if task["completed"]:
             status ="✅"
        else:
             status="❎" 
        print(f"{j} . {task['task']} {status}")  


  @staticmethod
  def delete_task():
        
        ToDolist.view_task()
        try:
                
            task_num =int(input("choose the task to  delete it: "))
            
            if task_num <1 or task_num>len(tasks):
                print("Invalid task number.")
                return
            
            tasks.remove(tasks[task_num-1])
            print("task marked deleted. ✅")

        except ValueError:
            print(" invalid input ,please enter a number") 

        Taskfile.save_tasks(tasks)  


  @staticmethod
  def edit_task():
        ToDolist.view_task()

        try:
                
            task_num =int(input("choose the number task to edit it: "))
                       
            if task_num <1 or task_num>len(tasks):
                print("Invalid task number.")
                return
            
            new_task=input("Enter new task: ").strip()

            if not new_task:
                print("invalid task ")
                return
            
            tasks[task_num-1]["task"]= new_task
            print("Task updated successfully. ✏️")

        except ValueError:
            print(" invalid input ,please enter a number")  

        Taskfile.save_tasks(tasks)     

def main():
 
    while True:
        
        print(message)
        choice = input("Enter your choice :")

        if  choice == "1": 
           ToDolist.add_task()

        elif choice == "2":
            ToDolist.mark_task_complete()

        elif choice =="3":
            ToDolist.delete_task()

        elif choice =="4":
            ToDolist.edit_task() 

        elif choice =="5":
            ToDolist.view_task()

        elif choice == "6":
            Taskfile.save_tasks(tasks)
            print("Goodbye! 👋")
            break

        else:
            print(f"wrong choice please enter one of this {message}")   
        

if __name__ == "__main__":
    main()

