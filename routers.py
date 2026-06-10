from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import *
from typing import List
from database import get_db
from crud import user_crud, category_crud, article_crud, comment_crud
from auth import hash_password, verify_password, create_access_token, SECRET_KEY, ALGORITHM
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.get("/users", response_model=list[UserRead])
async def get_users(
        db: AsyncSession = Depends(get_db)
):
    return await user_crud.get_all(db)


@router.get("/users/{user_id}", response_model=UserRead)
async def get_user(
        user_id: int,
        db: AsyncSession = Depends(get_db)
):
    user = await user_crud.get(db, user_id)

    if not user:
        raise HTTPException(404, "User not found")

    return user


@router.delete("/users/{user_id}")
async def delete_user(
        user_id: int,
        db: AsyncSession = Depends(get_db)
):
    user = await user_crud.delete(db, user_id)

    if not user:
        raise HTTPException(404, "User not found")

    return {"message": "User deleted"}


@router.post("/register")
async def register(
        user: UserCreate,
        db: AsyncSession = Depends(get_db)
):
    return await user_crud.create(
        db,
        username=user.username,
        email=user.email,
        hashed_password=hash_password(
            user.password
        )
    )


@router.post(
    "/login",
    response_model=Token
)
async def login(
        user: UserLogin,
        db: AsyncSession = Depends(get_db)
):
    db_user = await user_crud.get_by_email(
        db,
        user.email
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Wrong credentials"
        )

    if not verify_password(
            user.password,
            db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Wrong credentials"
        )

    token = create_access_token(
        {"sub": str(db_user.id)}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: AsyncSession = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid token"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = await user_crud.get(
        db,
        int(user_id)
    )

    if user is None:
        raise credentials_exception

    return user


@router.post("/categories", response_model=CategoryRead)
async def create_category(
        category: CategoryCreate,
        db: AsyncSession = Depends(get_db)
):
    return await category_crud.create(
        db,
        title=category.title
    )


@router.get("/categories", response_model=list[CategoryRead])
async def get_categories(
        db: AsyncSession = Depends(get_db)
):
    return await category_crud.get_all(db)


@router.get("/categories/{category_id}", response_model=CategoryRead)
async def get_category(
        category_id: int,
        db: AsyncSession = Depends(get_db)
):
    category = await category_crud.get(db, category_id)

    if not category:
        raise HTTPException(404, "Category not found")

    return category


@router.delete("/categories/{category_id}")
async def delete_category(
        category_id: int,
        db: AsyncSession = Depends(get_db)
):
    category = await category_crud.delete(db, category_id)

    if not category:
        raise HTTPException(404, "Category not found")

    return {"message": "Category deleted"}


@router.post("/articles")
async def create_article(
        article: ArticleCreate,
        db: AsyncSession = Depends(get_db),
        current_user=Depends(get_current_user)
):
    return await article_crud.create(
        db,
        title=article.title,
        description=article.description,
        category_id=article.category_id,
        author_id=current_user.id
    )


@router.get("/articles", response_model=list[ArticleRead])
async def get_articles(
        db: AsyncSession = Depends(get_db)
):
    return await article_crud.get_all(db)


@router.get("/articles/{article_id}", response_model=ArticleRead)
async def get_article(
        article_id: int,
        db: AsyncSession = Depends(get_db)
):
    article = await article_crud.get(db, article_id)

    if not article:
        raise HTTPException(404, "Article not found")

    return article


@router.patch("/articles/{article_id}")
async def update_article(
        article_id: int,
        article: dict,
        db: AsyncSession = Depends(get_db)
):
    updated = await article_crud.update(
        db,
        article_id,
        **article
    )

    if not updated:
        raise HTTPException(404, "Article not found")

    return updated


@router.delete("/articles/{article_id}")
async def delete_article(
        article_id: int,
        db: AsyncSession = Depends(get_db)
):
    article = await article_crud.delete(
        db,
        article_id
    )

    if not article:
        raise HTTPException(404, "Article not found")

    return {"message": "Article deleted"}


@router.post("/comments", response_model=CommentRead)
async def create_comment(
        comment: CommentCreate,
        db: AsyncSession = Depends(get_db)
):
    return await comment_crud.create(
        db,
        **comment.model_dump()
    )


@router.get("/comments", response_model=list[CommentRead])
async def get_comments(
        db: AsyncSession = Depends(get_db)
):
    return await comment_crud.get_all(db)


@router.get("/comments/{comment_id}", response_model=CommentRead)
async def get_comment(
        comment_id: int,
        db: AsyncSession = Depends(get_db)
):
    comment = await comment_crud.get(db, comment_id)

    if not comment:
        raise HTTPException(404, "Comment not found")

    return comment


@router.delete("/comments/{comment_id}")
async def delete_comment(
        comment_id: int,
        db: AsyncSession = Depends(get_db)
):
    comment = await comment_crud.delete(
        db,
        comment_id
    )

    if not comment:
        raise HTTPException(404, "Comment not found")

    return {"message": "Comment deleted"}
