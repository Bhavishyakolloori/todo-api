from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory storage
todos = []

# Define the JSON model BEFORE using it
class TodoItem(BaseModel):
    task: str

@app.get("/")
def home():
    return {"msg": "Welcome to To-Do API!"}

@app.post("/add")
def add_task(todo: TodoItem):
    todos.append(todo.task)
    return {"task_added": todo.task, "all_tasks": todos}

@app.get("/list")
def list_tasks():
    return {"todos": todos}

@app.put("/update/{old_task}")
def update_task(old_task: str, todo: TodoItem):
    if old_task in todos:
        index = todos.index(old_task)
        todos[index] = todo.task
        return {"message": f"'{old_task}' updated to '{todo.task}'", "todos": todos}
    return {"message": "Task not found", "todos": todos}

@app.delete("/delete/{task}")
def delete_task(task: str):
    if task in todos:
        todos.remove(task)
        return {"message": f"'{task}' removed", "todos": todos}
    return {"message": "Task not found", "todos": todos}
