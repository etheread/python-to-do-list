#to build simple to do app that uses files and what you need to build is in gemini chat
import view
import add
import delete


print("welcome to do list")

inp = input("write what you want to do(view/addtask/remove)")

if inp == "view" or inp == "View":
    view.view()
elif inp == "addTask" or inp == "addtask":
    taskInp = input("write what task you want to add")
    add.add(taskInp)
elif inp == "remove" or inp == "Remove":
    delete.remove()