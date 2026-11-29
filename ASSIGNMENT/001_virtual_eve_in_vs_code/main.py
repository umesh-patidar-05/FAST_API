from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Hello guyssss i am umesh in vs code"}

@app.get("/students")
def stulist():
    return {"students": "list of sudents in vs code"}
print("dosto students aa gae hai")


@app.get("/address")
def getaddress():
    return {"id":101,
            "name":"umesh in vs code",
            "city":"chennai in vs code"}
print("dosto students aa gae haiiii")