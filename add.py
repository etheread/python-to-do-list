def add(task):
    with open("task.txt","a") as file:
        file.write(task + "\n")
