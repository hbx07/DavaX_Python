from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from concurrent.futures import ThreadPoolExecutor
app = FastAPI(title="Math API")

# Pydantic schema for requests
class OperationInput(BaseModel):
    operation: str
    a: float = None
    b: float = None
    n: int = None
    number: int = None

# Database helper
def log_request(operation, input_data, result):
    with sqlite3.connect("db.sqlite") as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS operations (id INTEGER PRIMARY KEY, operation TEXT, input_data TEXT, result TEXT)",
        )
        conn.execute(
            "INSERT INTO operations (operation, input_data, result) VALUES (?, ?, ?)",
            (operation, input_data, str(result))
        )
        conn.commit()

# Math operations
def pow_op(a, b): return a ** b

def fib_op(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a

def fac_op(number):
    res = 1
    for i in range(2, number + 1): res *= i
    return res

@app.post("/operation/")
def do_operation(data: OperationInput):
    with ThreadPoolExecutor() as pool:
        if data.operation == "pow":
            if data.a is None or data.b is None:
                raise HTTPException(400, "Provide 'a' and 'b'")
            result = pool.submit(pow_op, data.a, data.b).result()
            inputs = f"a={data.a}, b={data.b}"
        elif data.operation == "fibonacci":
            if data.n is None:
                raise HTTPException(400, "Provide 'n'")
            result = pool.submit(fib_op, data.n).result()
            inputs = f"n={data.n}"
        elif data.operation == "factorial":
            if data.number is None:
                raise HTTPException(400, "Provide 'number'")
            result = pool.submit(fac_op, data.number).result()
            inputs = f"number={data.number}"
        else:
            raise HTTPException(400, "Invalid operation")
    log_request(data.operation, inputs, result)
    return {"operation": data.operation, "inputs": inputs, "result": result}