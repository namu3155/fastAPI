from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos= ()

class Todo(BaseModel):
    id: int
    title: str
    completed: bool
    priority:int
    category: str
    created_by: str

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return{
        "message": "Todo Added",
        "data": todo
    }

#fetch
@app.get("/todos")
def get_todos():
    return todos

#fetch single 
@app.get("/todos/{todos_id}")
def get_single_todo(todo_id: int):
    for todo in todos:
        if todo_id == todo_id:
            return todo
    return {"error": "Todo not found!!"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:

           todos[index]= updated_todo
        return{
            "message": "Data updated",
            "data": updated_todo
        }
    return {"error": "Todo not found"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo_id == todo_id:
            todos.pop(index)
            return{"message": "Data Deleted"}
    return {"error": "Todo not found"}