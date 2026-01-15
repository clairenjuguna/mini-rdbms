from rdbms.engine import Engine

def repl():
    engine = Engine()
    print("MiniRDBMS Interactive Shell")
    print("Type 'exit' to quit")

    while True:
        try:
            sql = input("MiniRDBMS > ").strip()
            if sql.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            if not sql:
                continue

            result = engine.execute(sql)
            print(result)

        except Exception as e:
            print("Error:", e)
