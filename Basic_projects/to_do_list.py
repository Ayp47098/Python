tasks=[]
while True:
    print("1. Add the tasks")
    print("2. view the tasks")
    print("3. complete the tasks")
    print("4. delete the task")
    print("5. exit()")

    choice=input("Enter your choice: ")
    #Add the task
    if choice=="1":
        task=input("Enter the task: ")
        tasks.append({
            "task":task,
            "done":False
        })
        print("Task added successfully!")

    #view the task
    if choice=="2":
        if len(tasks)==0:
            print("No tasks available")
        else:
            print("\nYour tasks:\n")
            for i,t in enumerate(tasks):
                status="✓" if t["done"] else "X"
                print(f"{i+1}. t[{'task'}] [{status}]")
    #complete the task
    elif choice=="3":
        if len(tasks)==0:
            print("No tasks available.")
        else:
            num=int(input("Enter task number to complete: "))
            if 1 <=num <= len(tasks):
                tasks[num-1]["done"]=True
                print("Task Marked completed!")
            else:
                print("Invalid task number")
    #delete the task
    elif choice=="4":
        if len(tasks)==0:
            print("no tasks available.")
        else:
            num=int(input("Enter the task number to delete: "))
            if 1<=num<=len(tasks):
                deleted=tasks.pop(num-1)
                print("Deleted:",deleted["task"])
            else:
                print("Invalid task number")
    #exit
    elif choice=="5":
        print("exiting todo app..")
        break
    else:
        print("invalid choice")