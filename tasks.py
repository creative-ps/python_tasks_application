import json

def get_tasks(tasks):
    try:
        with open("tasks.json","r", encoding="utf-8") as file: 
            contents = file.read()
            return json.loads(contents) if contents else []
    except FileNotFoundError:
        return tasks

def save_tasks(tasks):
    with open("tasks.json","w",encoding="utf-8") as file:
        json.dump(tasks, file )

def add_tasks(tasks, task):
     tasks.append(task)

def delete_task(tasks, task):
        tasks.pop(0)
        print("First task has been deleted.")

def view_task(tasks):
     if len(tasks) == 0:
        raise ValueError("Tasks list is empty.")
     else:
        for i in range(0, len(tasks)):
            print(f"{i+1}. {tasks[i]}")        

def add_view_delete_save_tasks():
        tasks = []
        tasks = get_tasks(tasks)   
        while True:
            task = input("Enter a task (or 'view' to see tasks, " \
            "'delete' to remove a task, 'quit' to exit): "
            ).strip().lower()
            if task == "":
                print("Please enter any task.")
                continue
            elif task == "view":
               try: 
                    view_task(tasks)  
               except ValueError as error:
                    print(error)       
               continue
            elif task == "delete":
                if len(tasks) > 0:
                    delete_task(tasks, task)
                    save_tasks(tasks)
                else:
                    print("Tasks list is empty.")
                continue
            elif task == 'quit':
                break
            else:
                add_tasks(tasks, task)
                save_tasks(tasks)

