from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Hello guyssss i am umesh"}

@app.get("/students")
def stulist():
    return {"students": "list of sudents"}
print("dosto students aa gae hai")


@app.get("/address")
def getaddress():
    return {"id":101,
            "name":"umesh",
            "city":"chennai"}
print("dosto students aa gae haiiii")