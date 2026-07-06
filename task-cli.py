import typer
from typing import Annotated
import json
import time
from pathlib import Path

app = typer.Typer(help="Task CLI Python Administration")

file_path = Path("tasks.json")

def load_tracks():
    if not file_path.is_file():
        return []
    with open("tasks.json","r") as file:
        return json.load(file)
    
def save_tasks(tasks):
    with open("tasks.json","w") as file:
        json.dump(tasks, file, indent=4)

@app.callback()
def callback():
    """Task CLI to manage the your task using the command line"""
    pass

@app.command()
def add(task_name: str):
    tasks=load_tracks()
    id=1
    if tasks == []:
        id = 0
    else:
        for i in range(len(tasks)):
            if tasks[i]["id"] > id:
                id=tasks[i]["id"]
    status="todo"
    createdAt=time.asctime()
    udpatedAt="NULL"
    task={
        "id": id+1,
        "status":status,
        "description":task_name,
        "createdAt":createdAt,
        "updatedAt":udpatedAt
    }
    tasks.append(task)
    save_tasks(tasks)
    typer.echo(f"Task added successfully (ID: {id+1})")
    return 0

@app.command()
def update(id:int, description:str):
    tasks=load_tracks()
    for i in range(len(tasks)):
        if tasks[i]["id"] == id:
            tasks[i]["description"]=description
            tasks[i]["updatedAt"]=time.asctime()
            save_tasks(tasks)
            return 0
    return 1

@app.command()
def delete(id:int):
    tasks=load_tracks()
    for i in range(len(tasks)):
        if tasks[i]["id"] == id:
            tasks.pop(i)
            save_tasks(tasks)
            return 0
    return 1

@app.command()
def list(filter: Annotated[str, typer.Argument()]=""):
    tasks=load_tracks()
    if filter == "":
        for i in range(len(tasks)):
            typer.echo(f"{tasks[i]}")
        return 0
    elif filter == "todo":
        for i in range(len(tasks)):
            if tasks[i]["status"] == "todo":
                typer.echo(f"{tasks[i]}")
        return 0
    elif filter == "done":
        for i in range(len(tasks)):
            if tasks[i]["status"] == "done":
                typer.echo(f"{tasks[i]}")
        return 0
    elif filter == "in-progress":
        for i in range(len(tasks)):
            if tasks[i]["status"] == "in-progress":
                typer.echo(f"{tasks[i]}")
        return 0
    else:
        typer.echo("Status not recognized")
        return 1
    
@app.command()
def mark_in_progress(id:int):
    tasks=load_tracks()
    for i in range(len(tasks)):
        if tasks[i]["id"] == id:
            tasks[i]["updatedAt"]=time.asctime()
            tasks[i]["status"]="In Progress"
            save_tasks(tasks)
            return 0
    return 1

@app.command()
def mark_done(id:int):
    tasks=load_tracks()
    for i in range(len(tasks)):
        if tasks[i]["id"] == id:
            tasks[i]["status"]="done"
            tasks[i]["updatedAt"]=time.asctime()
            save_tasks(tasks)
            return 0
    return 1

        
if __name__=="__main__":
    app()
