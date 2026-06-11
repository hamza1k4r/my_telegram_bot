import sqlite3
from datetime import datetime

DB_NAME = "course_bot.db"


def init_db():
    """إنشاء الجداول إذا لم تكن موجودة"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # جدول المستخدمين (الزيارات)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            join_date DATETIME
        )
    ''')

    # جدول طلبات الاشتراك والمبيعات
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            amount INTEGER,
            status TEXT, -- 'pending', 'approved', 'rejected'
            order_date DATETIME,
            action_date DATETIME
        )
    ''')
    conn.commit()
    conn.close()


def log_user(user_id, username, first_name):
    """تسجيل دخول أو زيارة مستخدم جديد"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
    if not cursor.fetchone():
        cursor.execute(
            "INSERT INTO users (user_id, username, first_name, join_date) VALUES (?, ?, ?, ?)",
            (user_id, username, first_name, datetime.now())
        )
        conn.commit()
    conn.close()


def create_order(user_id, username, amount=100000):
    """إنشاء طلب شراء جديد بحالة معلقة"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO orders (user_id, username, amount, status, order_date) VALUES (?, ?, ?, ?, ?)",
        (user_id, username, amount, 'pending', datetime.now())
    )
    order_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return order_id


def update_order_status(order_id, status):
    """تحديث حالة الطلب (مقبول أو مرفوض) مع تسجيل الوقت"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE orders SET status = ?, action_date = ? WHERE order_id = ?",
        (status, datetime.now(), order_id)
    )
    # جلب آيدي المستخدم لمعرفة من صاحب الطلب
    cursor.execute("SELECT user_id FROM orders WHERE order_id = ?", (order_id,))
    user_id = cursor.fetchone()[0]
    conn.commit()
    conn.close()
    return user_id


def get_stats():
    """جلب الإحصائيات الكاملة والجرد مع التواريخ"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # إجمالي الزيارات
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    # إجمالي الطلبات المقبولة (المبيعات الناجحة)
    cursor.execute("SELECT COUNT(*), SUM(amount) FROM orders WHERE status = 'approved'")
    approved_data = cursor.fetchone()
    total_sales = approved_data[0] if approved_data[0] else 0
    total_earnings = approved_data[1] if approved_data[1] else 0

    # تفاصيل المستخدمين المقبولين
    cursor.execute(
        "SELECT user_id, username, action_date FROM orders WHERE status = 'approved' ORDER BY action_date DESC")
    approved_users = cursor.fetchall()

    conn.close()

    return {
        "total_users": total_users,
        "total_sales": total_sales,
        "total_earnings": total_earnings,
        "approved_users": approved_users
    }