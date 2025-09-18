from fastapi import FastAPI
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from . import models
from .database import engine
from app.routers import posts, users, auth
from fastapi.middleware.cors import CORSMiddleware




#This tells SQLAlchemy to create all tables defined in your models.py file inside the database, using the provided engine.

#Basically → If tables don’t exist, it will make them.
#this line is not needed when using Alembic for migrations.
# models.Base.metadata.create_all(bind=engine)

#This is the main application object that will hold all routes, middleware, and settings.
app = FastAPI()

#CORS (Cross-Origin Resource Sharing) settings. so all websites can access this API.
#You can restrict origins in a production environment.
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Routers allow you to split your API into multiple files/modules (cleaner and more modular).
app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)


@app.get('/')
def root():
  return {"message":"Hello World!!!!"}

