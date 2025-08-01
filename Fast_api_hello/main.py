from fastapi import FastAPI,Path

app= FastAPI()

@app.get("/info/{username}/{user_id}")
def get_info(username:str ,user_id :int =Path (...,gt =0 , lt=100)):
    return {"username": username,"user_id" :user_id}




@app.get("/users/all")
def get_all_users():
    return {"users":[ "Urooj ","fatima", "hello "]}









# @app.get("/info/urooj")
# def read_root():
#     return {"username": "Urooj fatima hello "}

# @app.get("/info/ameen")
# def read_info():
#     return {"username": "ameen hello "}