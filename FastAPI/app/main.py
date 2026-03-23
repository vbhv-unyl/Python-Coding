from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange

app = FastAPI()

# Pydantic Model has a dict method, which converts any pydantic model to a dictionary
# dict is deprecated, use model_dump instead
class reel(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

posts = [
{
    "title":"Title 1",
    "content": "Content 1",
    "rating": "Rating 1"
},
{
    "title": "Title 2",
    "content": "Content 2",
    "rating": "Rating 2"
},
{
    "title": "Title 3",
    "content": "Content 3",
    "rating": "Rating 3"
}]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/posts")
async def get_posts():
    return {"posts": posts}

# @app.get("/posts/{id}")
# async def get_posts_by_id():
#     return {"Data": "Hello World!!"}

#This is a way in fastapi to restrict only integer ids
@app.get("/posts/{id}")
async def get_posts_by_id(id: int):
    return {"Data": "Hello World!!"}

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_posts(post: dict = Body(...)):
    print(post)
    return {"new_post": f"title: {post['title']}, content: {post['content']}"}

@app.post("/reels")
async def create_reels(reel: reel):
    # print(reel)
    # print(reel.dict()) -> This is deprecated
    # print(reel.model_dump())
    # print(reel.model_dump_json())

    # post_dict = reel.model_dump()
    # post_dict['id'] = randrange(0, 1**7)
    num = randrange(0, 1000000)
    print(num)
    posts.append(reel.model_dump())
    return {"data": reel}

@app.get("/status_code/{code}")
async def change_status_code(code: int, response: Response):
    # response.status_code = code
    # response.status_code = status.HTTP_504_GATEWAY_TIMEOUT
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Post not found")
    # return {"message": "Your code has been changed!!"}

@app.delete("/posts/{id}")
async def delete_post(id: int, response: Response):
    response.status_code = status.HTTP_204_NO_CONTENT
    # return {"message": "Post deleted!!"}
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
async def update_posts(id: int, post: Post):
    return Response(status_code=status.HTTP_202_ACCEPTED)