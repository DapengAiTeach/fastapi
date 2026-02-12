from fastapi import FastAPI, Body, Header

app = FastAPI()

@app.get("/hi")
def greet():
    return "Hello? World?"

@app.get("/hi/{who}")
def greet2(who):
    """带路径参数的接口"""
    return f"Hello? {who}?"

@app.get("/hi3")
def greet3(who: str):
    """带查询参数的接口"""
    return f"Hello? {who}?"

@app.post("/hi4")
def greet4(who: str = Body(embed=True)):
    """带请求体参数的接口"""
    return f"Hello? {who}?"

@app.get("/hi5")
def greet5(who: str = Header(...)):
    """带请求头参数的接口"""
    return f"Hello? {who}?"

@app.get("/agent")
def get_agent(user_agent:str = Header()):
    return user_agent