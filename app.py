from fastapi import FastAPI, HTTPException
from logic import AUTHOR, arithmetic_progression_sum

app = FastAPI(title="Arithmetic Progression Service")


@app.on_event("startup")
def on_startup():
    print(f"Виконавець: {AUTHOR}")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def calculate(n: int = 5):
    try:
        result = arithmetic_progression_sum(n)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return {
        "author": AUTHOR,
        "progression": "2, 4, 6, ...",
        "n": n,
        "sum": result,
    }