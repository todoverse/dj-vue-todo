"""
数据库迁移脚本：为 user 表添加 is_admin 字段
运行方式：cd backend && uv run python migrate_add_is_admin.py
"""

import sqlite3
import os

DB_PATH = "app.db"


def migrate():
    if not os.path.exists(DB_PATH):
        print(f"⚠️  数据库文件 {DB_PATH} 不存在，无需迁移")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 检查 is_admin 列是否已存在
    cursor.execute("PRAGMA table_info(user)")
    columns = [row[1] for row in cursor.fetchall()]

    if "is_admin" in columns:
        print("✅ is_admin 列已存在，无需迁移")
    else:
        print("🔧 正在添加 is_admin 列...")
        cursor.execute("ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0")
        conn.commit()
        print("✅ is_admin 列添加成功！")

    conn.close()


if __name__ == "__main__":
    migrate()
