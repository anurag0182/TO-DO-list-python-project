#STARTING WITH A FUNCATION
task = []
print("----WELCOME TO THE TASK MANAGER----")
def taska():
  

    total_task = int(input("Enter how many task you want to add: "))
    #USE A LOOP HERE
    for i in range(1, total_task+1):
        task_name = input( f"Enter task{i} = ")
        task.append(task_name)

    print(f"Today's Tasks are\n{task}")

while True:
    operation = int(input("1-Add a task\n2-update a task\n3-Delete a task\n4-View a task\n5-Exit the app: \n"))
    if operation ==1:
        add = input("Enter a task you want to add: ")
        task.append(add)
        print(f"task {add} has been added successfully!!!")

    elif operation ==2:
        new_value = input("Enter the task name you want to update!: ")
        if new_value in task:
            up = input("Enter new task: ")
            ind = task.index(new_value)
            task[ind] = up
            print(f"updated task {up}")
    
    elif operation ==3:
        dele_task = input("Whicj task you want to delete: ")
        if dele_task in task:
            ind = task.index(dele_task)
            del task[ind]
            print(f"Task{dele_task} has been deleted successfully!!")

    elif operation ==4:
        print(f"total task = {task}")

    elif operation ==5:
        print("Close the program!!!")
        break
    else:
        print("Choose the correct option!")