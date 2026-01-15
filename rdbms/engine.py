# rdbms/engine.py
from rdbms.parser import SQLParser

class Engine:
    def __init__(self):
        self.tables = {}  # {table_name: {"columns": {...}, "rows": []}}

    def execute(self, sql):
        sql = sql.strip()
        command = sql.split()[0].upper()

        if command == "CREATE":
            table_name, columns = SQLParser.parse_create(sql)
            if table_name in self.tables:
                raise Exception(f"Table '{table_name}' already exists.")
            self.tables[table_name] = {"columns": columns, "rows": []}
            return f"Table '{table_name}' created."

        elif command == "INSERT":
            table_name, values = SQLParser.parse_insert(sql)
            if table_name not in self.tables:
                raise Exception(f"Table '{table_name}' does not exist.")
            table = self.tables[table_name]
            row = {}
            for i, col in enumerate(table["columns"]):
                col_info = table["columns"][col]
                val = values[i]
                # Check primary/unique constraint
                if col_info.get("primary") or col_info.get("unique"):
                    for r in table["rows"]:
                        if r[col] == val:
                            raise Exception(f"Constraint violation on column '{col}'")
                row[col] = val
            table["rows"].append(row)
            return f"1 row inserted into '{table_name}'."

        elif command == "SELECT":
            table_name, where = SQLParser.parse_select(sql)
            if table_name not in self.tables:
                raise Exception(f"Table '{table_name}' does not exist.")
            table = self.tables[table_name]
            result = []
            for row in table["rows"]:
                if not where or row.get(where[0]) == where[1]:
                    result.append(row)
            return result

        elif command == "DELETE":
            table_name, where = SQLParser.parse_delete(sql)
            if table_name not in self.tables:
                raise Exception(f"Table '{table_name}' does not exist.")
            table = self.tables[table_name]
            new_rows = []
            deleted_count = 0
            for row in table["rows"]:
                if row.get(where[0]) == where[1]:
                    deleted_count += 1
                    continue
                new_rows.append(row)
            table["rows"] = new_rows
            return f"Rows deleted from '{table_name}'."

        else:
            raise Exception("Unsupported SQL command")
