from fastapi import FastAPI , HTTPException
from pydantic import BaseModel , Field
app = FastAPI()



Books = [
    {
    "Id" : 1,
    "Category" : "Tech Book",
    "Name" : "fastapiii",
    "Author" : "John",
    "Price" : 499
    },
    {
    "Id" : 2,
    "Category" : "Tech Book",
    "Name" : "Python",
    "Author" : "Gohn",
    "Price" : 599
    },
         
    {     
    "Id" : 3,
    "Category" : "Tech Book",
    "Name" : "SQL",
    "Author" : "AQL",
    "Price" : 699
    },
    {     
    "Id" : 4,
    "Category" : "Fiction",
    "Name" : "Atomic Habits",
    "Author" : "Habitten",
    "Price" : 399
    },
    {     
    "Id" : 5,
    "Category" : "Fiction",
    "Name" : "The art os being Alone",
    "Author" : "Rithvit",
    "Price" : 159
    },
    {
    "Id": 6,
    "Category": "Science",
    "Name": "Sapiens",
    "Author": "Yuval Noah Harari",
    "Price": 500,
    },
        ]

class book(BaseModel):
    Id :int
    Price : int # = Field(gt = 0 , le = 5000)
    Name : str  
    Author : str
    Category : str
    
@app.get("/Books/{Id}")
def return_book(Id : int):
    for i in Books:
        if i["Id"] == Id:
            return i
    raise HTTPException(
        status_code = 404,
        detail = "Not Found"
    )
    
@app.get("/books")
def return_all_books():
    return Books


@app.post("/newbooks")
def new_book(newbook : book):
    if newbook.Price < 0 or  newbook.Price > 5000:
            raise HTTPException(
               status_code = 422,
               detail = "Invalid Price"
            )
            
    for b in Books:
        if b["Id"] == newbook.Id or b["Author"] == newbook.Author:
            raise HTTPException(
                status_code = 400,
                detail = "Already exist"
            )
    
    Books.append(newbook.model_dump())
    return newbook
    
            
    
 