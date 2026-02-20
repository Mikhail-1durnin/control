create_items = """
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    bought INTEGER NOT NULL DEFAULT 0
)
"""

insert_item = "INSERT INTO items (name, bought) VALUES (?, ?)"

select_all = "SELECT id, name, bought FROM items ORDER BY id DESC"
select_bought = "SELECT id, name, bought FROM items WHERE bought = 1 ORDER BY id DESC"
select_unbought = "SELECT id, name, bought FROM items WHERE bought = 0 ORDER BY id DESC"

update_bought = "UPDATE items SET bought = ? WHERE id = ?"
update_name = "UPDATE items SET name = ? WHERE id = ?"

delete_item = "DELETE FROM items WHERE id = ?"