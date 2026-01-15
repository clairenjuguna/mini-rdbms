# rdbms/parser.py

class SQLParser:
    @staticmethod
    def parse_create(sql):
        # Simple: CREATE TABLE table_name (col TYPE PRIMARY/UNIQUE, ...)
        sql = sql.replace("CREATE TABLE", "").strip().rstrip(";")
        table_name = sql.split("(")[0].strip()
        cols_part = sql.split("(")[1].rstrip(")").strip()
        cols = {}
        for col_def in cols_part.split(","):
            parts = col_def.strip().split()
            col_name = parts[0]
            col_type = parts[1]
            col_info = {"type": col_type, "primary": False, "unique": False}
            if "PRIMARY" in parts:
                col_info["primary"] = True
            if "UNIQUE" in parts:
                col_info["unique"] = True
            cols[col_name] = col_info
        return table_name, cols

    @staticmethod
    def parse_insert(sql):
        sql = sql.replace("INSERT INTO", "").strip().rstrip(";")
        table_name = sql.split("VALUES")[0].strip()
        values_part = sql.split("VALUES")[1].strip().lstrip("(").rstrip(")")
        values = [v.strip().strip("'") for v in values_part.split(",")]
        return table_name, values

    @staticmethod
    def parse_select(sql):
        sql = sql.replace("SELECT * FROM", "").strip().rstrip(";")
        if "WHERE" in sql:
            table_name = sql.split("WHERE")[0].strip()
            condition = sql.split("WHERE")[1].strip()
            col, val = condition.split("=")
            return table_name, (col.strip(), val.strip().strip("'"))
        else:
            return sql.strip(), None

    @staticmethod
    def parse_delete(sql):
        sql = sql.replace("DELETE FROM", "").strip().rstrip(";")
        table_name = sql.split("WHERE")[0].strip()
        condition = sql.split("WHERE")[1].strip()
        col, val = condition.split("=")
        return table_name, (col.strip(), val.strip().strip("'"))
