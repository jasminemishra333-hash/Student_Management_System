from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def get_students():
    return{"students":["jasmine","tina","krishna"]}

@app.post("/students")
def post_students():
    return{"message":"students added successfully"}

@app.put("/students")
def put_students():
    return{"message":"student information is updated"}

@app.delete("/students")
def delete_students():
    return{"message":"student information is deleted successfully"}
