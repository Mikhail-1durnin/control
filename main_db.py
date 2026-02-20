import sqlite3
from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_items)
    conn.commit()
    conn.close()


def add_item(name: str, bought: int = 0) -> int:
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_item, (name, bought))
    conn.commit()
    item_id = cursor.lastrowid
    conn.close()
    return item_id


def get_items(filter_mode: str = "all"):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_mode == "bought":
        cursor.execute(queries.select_bought)
    elif filter_mode == "unbought":
        cursor.execute(queries.select_unbought)
    else:
        cursor.execute(queries.select_all)

    items = cursor.fetchall()  
    conn.close()
    return items


def set_bought(item_id: int, bought: int):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_bought, (bought, item_id))
    conn.commit()
    conn.close()


def delete_item(item_id: int):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_item, (item_id,))
    conn.commit()
    conn.close()