import json
import os


DB_PATH = "db/tables"


class Table:
    def __init__(self, name, schema):
        """
        name: table name
        schema: {
            column_name: {
                "type": "INT" | "TEXT",
                "primary": bool,
                "unique": bool
            }
        }
        """
        self.name = name
        self.schema = schema
        self.rows = []

    # -----------------------------
    # INSERT
    # -----------------------------
    def insert(self, row):
        # Validate columns
        for col in self.schema:
            if col not in row:
                raise Exception(f"Missing column: {col}")

        # Enforce PRIMARY & UNIQUE constraints
        for col, meta in self.schema.items():
            if meta.get("primary") or meta.get("unique"):
                for r in self.rows:
                    if r[col] == row[col]:
                        raise Exception(f"Constraint violation on column '{col}'")

        self.rows.append(row)

    # -----------------------------
    # SELECT
    # -----------------------------
    def select(self, where=None):
        if where is None:
            return self.rows

        column, value = where
        return [r for r in self.rows if r[column] == value]

    # -----------------------------
    # UPDATE
    # -----------------------------
    def update(self, where, updates):
        column, value = where
        for r in self.rows:
            if r[column] == value:
                for key, val in updates.items():
                    if key in self.schema:
                        r[key] = val

    # -----------------------------
    # DELETE
    # -----------------------------
    def delete(self, where):
        column, value = where
        self.rows = [r for r in self.rows if r[column] != value]

    # -----------------------------
    # SAVE TO DISK
    # -----------------------------
    def save(self):
        if not os.path.exists(DB_PATH):
            os.makedirs(DB_PATH)

        path = os.path.join(DB_PATH, f"{self.name}.json")
        with open(path, "w") as f:
            json.dump(
                {
                    "schema": self.schema,
                    "rows": self.rows
                },
                f,
                indent=2
            )

    # -----------------------------
    # LOAD FROM DISK
    # -----------------------------
    @staticmethod
    def load(name):
        path = os.path.join(DB_PATH, f"{name}.json")
        if not os.path.exists(path):
            raise Exception(f"Table '{name}' does not exist")

        with open(path, "r") as f:
            data = json.load(f)

        table = Table(name, data["schema"])
        table.rows = data["rows"]
        return table
