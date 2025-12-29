from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

while True:
    try:
        conn = psycopg2.connect(
           host='localhost',
           database='fastapi',
           user='postgres',
           password='@asdasd5655',
           cursor_factory=RealDictCursor
        )
        print("database connection is sucessfull")
        cursor = conn.cursor()   # ✅ FIXED
        break
    except Exception as error:
       print("connection failed to database")
       print("error :", error)

# this defines the schema of our post request 
class Post(BaseModel):
    title: str
    content: str
    published: bool = True   # optional schema 
    

app = FastAPI()

@app.get("/posts")
def post():
    cursor.execute(""" SELECT * FROM posts """)
    post = cursor.fetchall()
    return {"data": post}

@app.post("/posts")
def create_post(post:Post):
    cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s,%s,%s) RETURNING *  """, (post.title , post.content , post.published))
    conn.commit()
    new_post= cursor.fetchone()
    return {"data ": new_post}



