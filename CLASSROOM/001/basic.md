# FastAPI – Important Commands

## 1. Activate Virtual Environment

```bash
.\.venv\Scripts\activate
```

### What does it do?

It **activates the virtual environment** of the current project.

### Why do we use it?

A virtual environment keeps the project's Python packages **separate from other projects**.

After activation, the terminal usually shows:

```text
(.venv)
```

### Remember:

> `activate` = Turn ON / enter the project's virtual environment.

---

## 2. Install FastAPI and Uvicorn

```bash
python -m pip install fastapi uvicorn
```

### What does it do?

It installs two required packages:

- **FastAPI** → Used to build APIs.
- **Uvicorn** → Used to run the FastAPI application.

### Breakdown:

```text
python -m pip
```
Runs Python's `pip` module.

```text
install
```
Tells pip to install packages.

```text
fastapi
```
Installs the FastAPI framework.

```text
uvicorn
```
Installs the Uvicorn ASGI server.

### Remember:

> `pip install` = Install the required tools/packages.

---

## 3. Run FastAPI Application

```bash
python -m uvicorn main:app --reload
```

### What does it do?

It **starts/runs the FastAPI application** using the Uvicorn server.

### Breakdown:

```text
python -m uvicorn
```
Runs Uvicorn using Python.

```text
main:app
```

- `main` → `main.py` file
- `app` → FastAPI object created inside `main.py`

For example:

```python
from fastapi import FastAPI

app = FastAPI()
```

So:

```text
main:app
   ↓   ↓
file  object
```

```text
main.py → app
```

```text
--reload
```

Automatically restarts the server whenever you make changes to your code.

### Remember:

> `uvicorn main:app --reload` = Start the FastAPI application.

---

# 🔄 Complete Flow

```text
1. Activate virtual environment
        ↓
   .\.venv\Scripts\activate

2. Install required packages
        ↓
   python -m pip install fastapi uvicorn

3. Write FastAPI code in main.py
        ↓
   app = FastAPI()

4. Run the application
        ↓
   python -m uvicorn main:app --reload
```

## 🧠 Easy Analogy

| Command | Meaning |
|---|---|
| `.\.venv\Scripts\activate` | **Enter the room** |
| `python -m pip install fastapi uvicorn` | **Bring required tools into the room** |
| `python -m uvicorn main:app --reload` | **Start the work/application** |

### One-line revision

> **Activate → Install → Code → Run**