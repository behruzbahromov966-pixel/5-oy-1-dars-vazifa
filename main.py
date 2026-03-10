from fastapi import FastAPI
import uvicorn


app = FastAPI()


users = [
    {"id": 1, "name":"Behruz", "phone_number":"+998911772206", "manzili": "Toshkent"},
    {"id": 2, "name":"Habibjon", "phone_number":"+998950155020", "manzili": "Namangan"},
    {"id": 3, "name":"Bobomurod", "phone_number":"+998965005020", "manzili":"Fargona"},
    {"id": 4, "name":"Muhammaddiyor", "phone_number":"+998911882354", "mazili": "Andijon"}
]
@app.get("/users/")
def get_users():
    return users

@app.get("/users/{user_id}/")
def get_user_by_id(user_id: int) -> dict:
    for user in users:
        if user.get("id") == user_id:
            return user

@app.get("/users/{user_location}/")
def get_user_by_location(user_location: str) -> dict:
    for user in users:
        if user.get("manzili") == user_location:
            return user

if __name__=="__main__":
    uvicorn.run(app)