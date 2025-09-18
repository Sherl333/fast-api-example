from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from .. import models, schemas, utils, oauth2
from ..database import get_db


router = APIRouter(
   prefix="/posts",
   tags=["Posts"]
)


@router.get("/", response_model= List[schemas.PostResponse])
def get_posts(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit:int=10,search:Optional[str]=""):
  # cur.execute("""
  #     SELECT * FROM posts;
  # """)
  # all_posts = cur.fetchall()

  all_posts = db.query(models.Posts).filter(models.Posts.title.contains(search)).limit(limit).all()
  return all_posts


@router.get("/latest")
def get_latest_post(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
  # cur.execute("""
  #     SELECT * FROM posts order by created_at desc limit 1;
  # """)
  # latest_post = cur.fetchone()
  latest_post = db.query(models.Posts).order_by(models.Posts.created_at.desc()).first()
  return latest_post

@router.get("/{id}")
def get_post(id:int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
  # cur.execute(f"""
  #     SELECT * FROM posts where id = {id}
  # """)
  # post = cur.fetchone()
  post = db.query(models.Posts).filter(models.Posts.id == id).first()
  if not post:
    raise HTTPException(status_code=404, detail="Post not found")
  return post

@router.post("/", status_code=status.HTTP_201_CREATED , response_model=schemas.PostResponse)
def create_post(new_post:schemas.Posts, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
#   cur.execute("""
#   INSERT INTO posts (title, content, upload_status, ratings) VALUES (%s,%s,%s, %s) RETURNING *;
# """, (new_post.title,new_post.content, new_post.upload_status, new_post.ratings))
#   post = cur.fetchone()
#   conn.commit()
  new_post.owner_id = current_user.id
  post = models.Posts(**new_post.dict())
  db.add(post)
  db.commit()
  db.refresh(post)
  return post


@router.put("/{id}", response_model=schemas.PostResponse)
def update_post(id: int, update_post: schemas.UpdatedPost, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # update_data = update_post.dict(exclude_unset=True)  # only provided fields
    # if not update_data:
    #     raise HTTPException(status_code=400, detail="No fields provided for update")

    # # Build dynamic SET clause
    # set_clause = ", ".join([f"{key} = %s" for key in update_data.keys()])
    # values = list(update_data.values())
    # values.routerend(str(id))  # add id for WHERE clause

    # query = f"UPDATE posts SET {set_clause} WHERE id = %s RETURNING *"

    # cur.execute(query, values)
    # updated_post = cur.fetchone()
    # conn.commit()
    if current_user.id != update_post.owner_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this post")
    post_query = db.query(models.Posts).filter(models.Posts.id == id)
    updated_post_data = update_post.dict(exclude_unset=True)
    if not updated_post_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    post_query.update(updated_post_data, synchronize_session=False)
    db.commit()
    updated_post = post_query.first() 
    if updated_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return  updated_post


@router.delete("/{id}")
def delete_post(id:int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
#   cur.execute(f"""
#   DELETE FROM posts where id = %s RETURNING *
# """, str(id))
#   deleted_post = cur.fetchone()
#   conn.commit()
  if current_user.id != models.Posts.owner_id:
      raise HTTPException(status_code=403, detail="Not authorized to delete this post")
  deleted_post = db.query(models.Posts).filter(models.Posts.id == id).first()
  if deleted_post:
      db.delete(deleted_post)
      db.commit()
  if deleted_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
  return{"message":f"post deleted of id {id}"}