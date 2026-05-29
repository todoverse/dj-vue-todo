"""
初始化脚本：创建默认管理员账号
运行方式：cd backend && uv run python create_admin.py
"""

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ADMIN_USERNAME = "admin"
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "admin123"


def create_admin():
    with Session(engine) as session:
        # 检查是否已存在
        existing = session.exec(
            select(User).where(User.username == ADMIN_USERNAME)
        ).first()
        if existing:
            # 确保现有 admin 是管理员
            if not existing.is_admin:
                existing.is_admin = True
                session.add(existing)
                session.commit()
                print(f"✅ 已将用户 {ADMIN_USERNAME} 更新为管理员")
            else:
                print(f"✅ 管理员账号 {ADMIN_USERNAME} 已存在")
            return

        # 创建新管理员
        admin = User(
            username=ADMIN_USERNAME,
            email=ADMIN_EMAIL,
            full_name="系统管理员",
            hashed_password=pwd_context.hash(ADMIN_PASSWORD),
            is_active=True,
            is_admin=True,
        )
        session.add(admin)
        session.commit()
        print(f"✅ 管理员账号创建成功！")
        print(f"   用户名: {ADMIN_USERNAME}")
        print(f"   密码:   {ADMIN_PASSWORD}")


if __name__ == "__main__":
    create_admin()
