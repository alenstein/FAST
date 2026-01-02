from typing import Union, Optional

from fastapi import FastAPI
from fastapi.params import Body

from pydantic import BaseModel
app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

@app.get("/hello/world")
def read_root():
    return "Hello World"

@app.post("/createposts")
def create_posts(new_post: Post):
    print(new_post.title)
    return {"new_post": f"title: {new_post.title} content: {new_post.content}"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}