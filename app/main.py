from fastapi import FastAPI
from .database import Base, engine
from .routers import wheel_specs

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)

# register routers
app.include_router(wheel_specs.router)

@app.get("/")
def root():
    return {"message": "KPA Backend Running"}