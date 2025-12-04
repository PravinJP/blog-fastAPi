from fastapi import FastAPI, HTTPException
from app.schema import PostCreate
from app.schema import PostResponse

app = FastAPI()

text_posts = {
    "1": {"title": "Post 1", "content": "This is the first test post"},
    "2": {"title": "Post 2", "content": "Exploring FastAPI with sample data"},
    "3": {"title": "Post 3", "content": "Learning how to build an API"},
    "4": {"title": "Post 4", "content": "Practicing CRUD operations"},
    "5": {"title": "Post 5", "content": "FastAPI feels smooth and fast"},
    "6": {"title": "Post 6", "content": "Testing dynamic routing with path params"},
    "7": {"title": "Post 7", "content": "Understanding async endpoints soon"},
    "8": {"title": "Post 8", "content": "Trying out uv and hot reload"},
    "9": {"title": "Post 9", "content": "Playing with fake test data"},
    "10": {"title": "Post 10", "content": "Final test post for this practice"}
}


@app.get("/posts")
def get_all_posts(limit:int=None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id: int):
    id = str(id)  # keys are strings
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts.get(id)

@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content}
    new_id = str(max(map(int, text_posts.keys())) + 1)
    text_posts[new_id] = new_post
    return new_post


