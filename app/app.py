from fastapi import FastAPI, Form, File, UploadFile
from app.schemas import User, UserRegister

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/items")
def create_item(name: str, price: float):
    return {"name": name, "price": price}


@app.put("/items/{item_id}")
def update_item(item_id: int, name: str, price: float):
    return {"item_id": item_id, "name": name, "price": price}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"item_id": item_id, "status": "deleted"}


# path parameter example
@app.get("/users_id/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id}


# query parameter example
@app.get("/users/")
def read_user(user_id: int, name: str = None):
    return {user_id: user_id, "name": name}


# combined path and query parameter example
@app.get("/products/{product_id}/details")
def read_product_details(product_id: int, include_reviews: bool = False):
    if include_reviews:
        return {
            "product_id": product_id,
            "include_reviews": "Product details with reviews",
        }
    else:
        return {
            "product_id": product_id,
            "include_reviews": "Product details without reviews",
        }


# request body


@app.post("/users/")
async def create_user(user: User):
    return {"sender_name": user.name, "Sender_age": user.age}


# response model
@app.post("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    return {"name": "John Doe", "age": 30}


# data validation example
@app.post("/users_register/")
async def register_user(user: UserRegister):
    return {"registered_name": user.username, "registered_age": user.age}


# form data
@app.post("/login/")
async def login(username: str = Form(...), password: str = Form(...)):
    u = {"username": username, "message": "login successful"}
    return u


# upload file
@app.post("/uploadfile/")
async def create_upload_file(file: UploadFile = File(...)):
    return {"filename": f"{file.filename} uploaded successfully"}


# save uploaded file
@app.post("/savefile/")
async def save_upload_file(file: UploadFile = File(...)):
    with open(f"uploaded/{file.filename}", "wb") as f:
        f.write(file.file.read())
    return {"message": f"{file.filename} saved successfully"}


# upload multiple files
@app.post("/multiplefiles/")
async def create_multiple_files(files: list[UploadFile] = File(...)):
    return {"filenames": [file.filename for file in files]}


# save multiple files
@app.post("/savemultiplefiles/")
async def save_mult_file(files: list[UploadFile] = File(...)):
    for file in files:
        with open(f"uploaded/{file.filename}", "wb") as f:
            f.write(file.file.read())
    return {
        "message": f"{len(files)} files saved successfully with the names {[file.filename for file in files]}"
    }
