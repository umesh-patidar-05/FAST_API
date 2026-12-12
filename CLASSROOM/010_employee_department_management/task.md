ASSIGNMENT: ADVANCED FASTAPI – EMPLOYEE MANAGEMENT SYSTEM

**Technology Stack:** Python, FastAPI, Pydantic, SQLAlchemy ORM and MySQL  
**Assignment Type:** Practical Development  
**Total Tasks:** 10

 Problem Statement

You have already developed an Employee Management System using FastAPI and SQLAlchemy with a One-to-Many relationship between Department and Employee.

The existing application supports basic CRUD operations, database connectivity, Pydantic validation and custom exception handling.

Now, you are required to extend the existing application by implementing the following 10 additional functionalities.

For every task, you must define appropriate input parameters, perform database operations using SQLAlchemy ORM, validate the input, handle exceptions wherever required and return the expected JSON response with the correct HTTP status code.

---

 QUESTION 1: Retrieve All Employees Belonging to a Particular Department

**Objective:**

Develop a functionality to retrieve all employees associated with a specific department.

**Functional Requirements:**

1. The system should accept a department ID as input.
2. First, verify whether the given department exists.
3. Retrieve all employees associated with that department.
4. If the department does not exist, generate an appropriate exception.
5. If the department exists but has no employees, return an empty list.

**Input:**

- Department ID: 1

**Expected HTTP Status Codes:**

- 200 OK – Employees retrieved successfully.
- 404 Not Found – Department does not exist.

**Expected Output:**

```json
[
    {
        "employee_id": 1,
        "employee_name": "Rahul Sharma",
        "salary": 45000,
        "department_id": 1
    },
    {
        "employee_id": 3,
        "employee_name": "Amit Patel",
        "salary": 55000,
        "department_id": 1
    }
]
```

---

## QUESTION 2: Search Employees by Name

**Objective:**

Develop a search functionality that allows users to search employees using their names.

**Functional Requirements:**

1. Accept an employee name or keyword as a query parameter.
2. Search the employee table for records containing the specified keyword.
3. The search should be case-insensitive.
4. Return all matching employee records.
5. If no matching employee is found, return an empty list.

**Input:**

- Search keyword: Rahul

**Expected HTTP Status Codes:**

- 200 OK – Search operation completed successfully.
- No matching records should also return 200 OK with an empty list.

**Expected Output:**

```json
[
    {
        "employee_id": 1,
        "employee_name": "Rahul Sharma",
        "salary": 45000,
        "department_id": 1
    },
    {
        "employee_id": 5,
        "employee_name": "Rahul Verma",
        "salary": 60000,
        "department_id": 2
    }
]
```

---

## QUESTION 3: Retrieve Employees Within a Given Salary Range

**Objective:**

Develop a functionality to retrieve employees whose salaries fall within a specified minimum and maximum salary range.

**Functional Requirements:**

1. Accept minimum salary and maximum salary as input parameters.
2. Retrieve employees whose salaries are greater than or equal to the minimum salary and less than or equal to the maximum salary.
3. Validate that the minimum salary is not greater than the maximum salary.
4. Return all matching employee records.
5. If no employees match the given range, return an empty list.

**Input:**

- Minimum Salary: 30000
- Maximum Salary: 60000

**Expected HTTP Status Codes:**

- 200 OK – Valid salary range.
- 422 Unprocessable Entity – Invalid input format or failed parameter validation.
- 400 Bad Request – Minimum salary is greater than maximum salary.

**Expected Output:**

```json
[
    {
        "employee_id": 1,
        "employee_name": "Rahul Sharma",
        "salary": 45000,
        "department_id": 1
    },
    {
        "employee_id": 2,
        "employee_name": "Amit Patel",
        "salary": 35000,
        "department_id": 2
    }
]
```

---

## QUESTION 4: Find the Highest-Paid Employee in the Organization

**Objective:**

Develop a functionality to identify the employee receiving the highest salary in the entire organization.

**Functional Requirements:**

1. Retrieve employee records from the database.
2. Identify the employee having the maximum salary.
3. Return complete employee information.
4. If multiple employees have the same highest salary, return one employee using a consistent tie-breaking condition.
5. If no employees exist, return an appropriate error response.

**Input:**

No input parameters are required.

**Expected HTTP Status Codes:**

- 200 OK – Highest-paid employee retrieved successfully.
- 404 Not Found – No employee records available.

**Expected Output:**

```json
{
    "employee_id": 3,
    "employee_name": "Amit Patel",
    "salary": 85000,
    "department_id": 1
}
```

---

## QUESTION 5: Retrieve Employees in Descending Order of Salary

**Objective:**

Develop a functionality to retrieve all employees arranged according to their salary, starting from the highest salary.

**Functional Requirements:**

1. Retrieve all employee records.
2. Arrange employees in descending order of salary.
3. Employees receiving higher salaries must appear first.
4. If two employees have the same salary, arrange them using employee ID as a secondary sorting condition.
5. Return the complete employee list.

**Input:**

No input parameters are required.

**Expected HTTP Status Codes:**

- 200 OK – Employee records retrieved successfully.

**Expected Output:**

```json
[
    {
        "employee_id": 3,
        "employee_name": "Amit Patel",
        "salary": 85000,
        "department_id": 1
    },
    {
        "employee_id": 5,
        "employee_name": "Rahul Verma",
        "salary": 60000,
        "department_id": 2
    },
    {
        "employee_id": 1,
        "employee_name": "Rahul Sharma",
        "salary": 45000,
        "department_id": 1
    }
]
```

---

## QUESTION 6: Update Only the Salary of an Employee

**Objective:**

Develop a functionality to update only the salary of an existing employee without modifying their name or department.

**Functional Requirements:**

1. Accept employee ID as a path parameter.
2. Accept the new salary through the request body.
3. Verify whether the employee exists.
4. Validate that the new salary is greater than zero.
5. Update only the salary field.
6. Preserve all other employee information.
7. Return a confirmation message after successful updation.

**Input:**

Employee ID: 1

Request Body:

```json
{
    "salary": 75000
}
```

**Expected HTTP Status Codes:**

- 200 OK – Salary updated successfully.
- 404 Not Found – Employee does not exist.
- 422 Unprocessable Entity – Invalid input data.
- 400 Bad Request – Salary is zero or negative.

**Expected Output:**

```json
{
    "message": "Employee salary updated successfully",
    "employee_id": 1,
    "new_salary": 75000
}
```

---

## QUESTION 7: Transfer an Employee from One Department to Another

**Objective:**

Develop a functionality to transfer an existing employee from their current department to another department.

**Functional Requirements:**

1. Accept employee ID as a path parameter.
2. Accept the new department ID through the request body.
3. Verify that the employee exists.
4. Verify that the destination department exists.
5. Update the department association of the employee.
6. Employee name and salary must remain unchanged.
7. Return the previous and new department IDs after successful transfer.

**Input:**

Employee ID: 1

Request Body:

```json
{
    "department_id": 2
}
```

**Expected HTTP Status Codes:**

- 200 OK – Employee transferred successfully.
- 404 Not Found – Employee does not exist.
- 400 Bad Request – Destination department does not exist.

**Expected Output:**

```json
{
    "message": "Employee transferred successfully",
    "employee_id": 1,
    "old_department_id": 1,
    "new_department_id": 2
}
```

---

## QUESTION 8: Calculate Total Number of Employees in a Department

**Objective:**

Develop a functionality to calculate how many employees are currently working in a particular department.

**Functional Requirements:**

1. Accept department ID as a path parameter.
2. Verify whether the department exists.
3. Calculate the total number of employees associated with that department.
4. Return department ID, department name and total employee count.
5. If the department has no employees, return zero.

**Input:**

Department ID: 1

**Expected HTTP Status Codes:**

- 200 OK – Employee count retrieved successfully.
- 404 Not Found – Department does not exist.

**Expected Output:**

```json
{
    "department_id": 1,
    "department_name": "IT",
    "total_employees": 15
}
```

---

## QUESTION 9: Calculate Average Salary of Employees Department-Wise

**Objective:**

Develop a functionality to calculate the average salary of employees working in a particular department.

**Functional Requirements:**

1. Accept department ID as a path parameter.
2. Verify whether the department exists.
3. Calculate the average salary of all employees belonging to that department.
4. Return department ID, department name and average salary.
5. If the department has no employees, return null as the average salary.

**Input:**

Department ID: 1

**Expected HTTP Status Codes:**

- 200 OK – Average salary calculated successfully.
- 404 Not Found – Department does not exist.

**Expected Output:**

```json
{
    "department_id": 1,
    "department_name": "IT",
    "average_salary": 55000
}
```

---

## QUESTION 10: Implement Pagination for Employee Records

**Objective:**

Develop a pagination functionality that retrieves employee records in smaller groups instead of returning all employee records in a single response.

**Functional Requirements:**

1. Accept page number and page size as query parameters.
2. The default page number should be 1.
3. The default page size should be 5.
4. Retrieve only the records belonging to the requested page.
5. Calculate the total number of employees.
6. Calculate the total number of available pages.
7. Page number and page size must always be positive.
8. Return pagination information along with employee records.
9. Use a consistent ordering of records.

**Input:**

- Page Number: 1
- Page Size: 5

**Expected HTTP Status Codes:**

- 200 OK – Pagination completed successfully.
- 422 Unprocessable Entity – Invalid page number or page size.

**Expected Output:**

```json
{
    "page": 1,
    "limit": 5,
    "total_employees": 25,
    "total_pages": 5,
    "employees": [
        {
            "employee_id": 1,
            "employee_name": "Rahul Sharma",
            "salary": 45000,
            "department_id": 1
        },
        {
            "employee_id": 2,
            "employee_name": "Amit Patel",
            "salary": 35000,
            "department_id": 2
        }
    ]
}
```

---