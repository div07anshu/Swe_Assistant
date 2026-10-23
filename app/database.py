import aiosqlite


async def create_tasks_table(database_path: str) -> None:
    async with aiosqlite.connect(database_path) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                chat_id INTEGER NOT NULL,
                prompt TEXT NOT NULL,
                status TEXT NOT NULL,
                response TEXT,
                error TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """
        )
        await db.commit()


async def task_insertion(
    database_path: str, task_id: str, chat_id: int, prompt: str
) -> None:
    async with aiosqlite.connect(database_path) as db:
        await db.execute(
            """
            INSERT INTO tasks (id, chat_id, prompt, status)
            VALUES (?, ?, ?, ?)
            """,
            (task_id, chat_id, prompt, "pending"),
        )
        await db.commit()
