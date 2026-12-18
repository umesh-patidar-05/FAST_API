# FastAPI Project Setup & Workflow Guide

This guide explains the step-by-step process of setting up and running a **FastAPI** application, along with simple definitions and the exact purpose of each command.

---

## 🔄 Step-by-Step Workflow

```text
1. Create virtual environment
          ↓
   python -m venv .venv

2. Activate virtual environment
          ↓
   .\.venv\Scripts\activate

3. Install required packages
          ↓
   python -m pip install fastapi uvicorn
   
   pip install uvicorn fastapi pydantic sqlalchemy pymysql

   python -m pip install 'Python-jose[cryptography]'

4. Write FastAPI code in main.py
          ↓
   app = FastAPI()

5. Run the application
          ↓
   python -m uvicorn main:app --reload
```

---

## 📖 Detailed Breakdown: Definitions & How It Works

### 1. Create a Virtual Environment
* **Command:**
  ```bash
  python -m venv .venv
  ```
* **Definition:** A virtual environment is an isolated workspace for your Python project. It keeps the dependencies and packages required by different projects separate from your global Python installation.
* **How it works:** 
  * `python -m venv` runs Python's built-in virtual environment module.
  * `.venv` is the name of the folder created to store this isolated Python environment.
* **Analogy:** *Building an empty, separate room specifically for this project.*

---

### 2. Activate the Virtual Environment
* **Command (Windows PowerShell/CMD):**
  ```bash
  .\.venv\Scripts\activate
  ```
  *(Note: On macOS/Linux, use `source .venv/bin/activate`)*
* **Definition:** Activation switches your terminal session so that any Python or `pip` commands you run use the isolated environment instead of your computer's main Python setup.
* **How it works:** It executes the `activate` script inside the `.venv` folder. Once activated, you will see `(.venv)` appear at the beginning of your terminal prompt.
* **Analogy:** *Walking inside the room and closing the door behind you.*

---

### 3. Install Required Packages
* **Command:**
  ```bash
  python -m pip install fastapi uvicorn
  ```
* **Definition:** 
  * **FastAPI:** A modern, high-performance Python web framework used for building APIs.
  * **Uvicorn:** An ASGI (Asynchronous Server Gateway Interface) web server that allows Python web applications like FastAPI to receive and respond to web requests.
* **How it works:** `pip` (Python's package installer) downloads `fastapi` and `uvicorn` from the internet and installs them strictly inside your active `.venv` folder.
* **Analogy:** *Bringing the required tools and machinery into your room.*

---

### 4. Write the FastAPI Code
* **File:** `main.py`
* **Code:**
  ```python
  from fastapi import FastAPI

  app = FastAPI()

  @app.get("/")
  def read_root():
      return {"message": "Hello, FastAPI!"}
  ```
* **Definition:** `app = FastAPI()` creates an instance of the FastAPI application. This `app` object is the main point of interaction for creating all your API routes and endpoints.
* **How it works:** You define URL paths (like `/`) and link them to Python functions that return data (usually in JSON format).
* **Analogy:** *Setting up your workbench and blueprints inside the room.*

---

### 5. Run the Application
* **Command:**
  ```bash
  python -m uvicorn main:app --reload
  ```
* **Definition:** Starts the local development server so you can access your API in a web browser or API testing tool (like Postman or Swagger UI).
* **How it works:**
  * `uvicorn`: Starts the web server.
  * `main`: Tells Uvicorn to look inside the `main.py` file.
  * `app`: Tells Uvicorn to run the `app = FastAPI()` object created inside `main.py`.
  * `--reload`: Automatically restarts the server whenever you save changes to your code (used during development).
* **Analogy:** *Turning on the machines and starting the work.*

---

## 📊 Quick Reference Table

| Step | Command | Simple Meaning | Technical Purpose |
| :--- | :--- | :--- | :--- |
| **1** | `python -m venv .venv` | Create the room | Creates an isolated `.venv` directory for project dependencies. |
| **2** | `.\.venv\Scripts\activate` | Enter the room | Routes terminal Python/pip commands to the `.venv` environment. |
| **3** | `python -m pip install fastapi uvicorn` | Bring tools into the room | Installs the FastAPI framework and Uvicorn server locally. |
| **4** | `app = FastAPI()` *(in `main.py`)* | Set up the workbench | Initializes the FastAPI application instance. |
| **5** | `python -m uvicorn main:app --reload` | Start the work | Launches the live server with auto-reload enabled for development. |




# Pydantic

## What is Pydantic?

Pydantic is a Python library used for **data validation and data parsing**.

It is commonly used with **FastAPI** to validate request data.

---

# Pydantic Installation

## Install Pydantic

```bash
python -m pip install pydantic
```


## Show Pydantic Details

```bash
pip show pydantic
