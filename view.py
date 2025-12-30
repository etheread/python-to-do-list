def view():
    with open("task.txt","r") as file:
        print(file.read())
        file.close()