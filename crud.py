from sqlalchemy import select
from models import User, Category, Article, Comment
from sqlalchemy.ext.asyncio import AsyncSession


class BaseCRUD:
    def __init__(self, model):
        self.model = model

    async def get(self, db: AsyncSession, obj_id: int):
        result = await db.execute(
            select(self.model).where(self.model.id == obj_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self, db: AsyncSession):
        result = await db.execute(select(self.model))
        return result.scalars().all()

    async def create(self, db: AsyncSession, **data):
        obj = self.model(**data)

        db.add(obj)
        await db.commit()
        await db.refresh(obj)

        return obj

    async def update(self, db: AsyncSession, obj_id: int, **data):
        obj = await self.get(db, obj_id)

        if not obj:
            return None

        for field, value in data.items():
            if hasattr(obj, field):
                setattr(obj, field, value)

        await db.commit()
        await db.refresh(obj)

        return obj

    async def delete(self, db: AsyncSession, obj_id: int):
        obj = await self.get(db, obj_id)

        if obj:
            await db.delete(obj)
            await db.commit()
        return obj


class UserCRUD(BaseCRUD):
    def __init__(self):
        super().__init__(User)

    async def get_by_email(
            self,
            db: AsyncSession,
            email: str
    ):
        result = await db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()


user_crud = UserCRUD()
category_crud = BaseCRUD(Category)
article_crud = BaseCRUD(Article)
comment_crud = BaseCRUD(Comment)
