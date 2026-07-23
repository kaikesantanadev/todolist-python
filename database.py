import sqlite3

class TodoDatabase:
    def __init__(self, db_name="todo.db"):
        self.connection = sqlite3.connect(db_name)
        self.connection.row_factory = sqlite3.Row
        self.create_table()

    def create_table(self):
        with self.connection():
            self.connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_name TEXT NOT NULL,
                is_done INTEGER DEFAULT 0
            )
        """)

    def add_task(self, task_name):
        with self.connection:
            self.connection.execute(
                "INSERT INTO tasks (task_name) VALUES (?)",
                (task_name,)
            )

    def get_all_tasks(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, task_name, is_done FROM tasks")
        return cursor.fetchall()

    def mark_task_done(self, task_id, is_done=1):
        with self.connection:
            self.connection.execute(
                "UPDATE tasks SET is_done = ? WHERE id = ?",
                (is_done, task_id)
            )

    def delete_task(self, task_id):
        with self.connection:
            self.connection.execute("DELETE FROM tasks WHERE id = ?", (task_id))

    def close(self):
        self.connection.close()