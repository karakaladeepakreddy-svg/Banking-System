"""Add the admin reply columns to the messages table of an older database."""
import os
import sqlite3
import sys


def migrate_db(path):
    if not os.path.exists(path):
        sys.exit(f"No database at {path}")
    conn = sqlite3.connect(path)
    columns = [row[1] for row in conn.execute("PRAGMA table_info(messages)")]
    if "admin_reply" not in columns:
        conn.execute("ALTER TABLE messages ADD COLUMN admin_reply VARCHAR")
    if "replied_at" not in columns:
        conn.execute("ALTER TABLE messages ADD COLUMN replied_at DATETIME")
    conn.commit()
    conn.close()
    print("messages table is up to date")


if __name__ == "__main__":
    migrate_db(sys.argv[1] if len(sys.argv) > 1 else "banking.db")
