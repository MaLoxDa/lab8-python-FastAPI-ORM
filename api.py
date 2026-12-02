import uvicorn
from fastapi import FastAPI

from config import DBSettings
from models import Role, User
from response_models import UserCreate, UserResponse

app = FastAPI(
    title="FastAPI + ORM",
    description="API для учёта пользователей и их ролей",
    docs_url="/docs",
    redoc_url="/redoc",
)


def user_to_response(user: User) -> dict:
    return {
        "id": user.id,
        "name": user.name,
        "role": {"id": user.role.id, "name": user.role.name},
    }


@app.get("/users/{user_id}", response_model=UserResponse | None)
def get_user(user_id: int):
    try:
        with DBSettings.get_session() as conn:
            user = conn.query(User).filter(User.id == user_id).first()
            if user is None:
                return None
            return user_to_response(user)
    except Exception:
        return None


@app.post("/users", response_model=UserResponse | None)
def create_user(name: str, role: str):
    new_user = UserCreate(name=name, role=role)
    try:
        with DBSettings.get_session() as conn:
            db_role = conn.query(Role).filter(Role.name == new_user.role).first()
            if db_role is None:
                return None
            user = User(name=new_user.name, role_id=db_role.id)
            conn.add(user)
            conn.commit()
            return {
                "id": user.id,
                "name": user.name,
                "role": {"id": db_role.id, "name": db_role.name},
            }
    except Exception:
        return None


@app.put("/users/{user_id}", response_model=UserResponse | None)
def update_user(user_id: int, name: str, role: str):
    try:
        with DBSettings.get_session() as conn:
            user = conn.query(User).filter(User.id == user_id).first()
            db_role = conn.query(Role).filter(Role.name == role).first()
            if user is None or db_role is None:
                return None
            user.name = name
            user.role_id = db_role.id
            conn.commit()
            return {
                "id": user.id,
                "name": user.name,
                "role": {"id": db_role.id, "name": db_role.name},
            }
    except Exception:
        return None


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    try:
        with DBSettings.get_session() as conn:
            user = conn.query(User).filter(User.id == user_id).first()
            if user is None:
                return None
            conn.delete(user)
            conn.commit()
            return {"message": "Пользователь удалён", "id": user_id}
    except Exception:
        return None


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
