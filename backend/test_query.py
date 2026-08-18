from app.db.connection import db


def main() -> None:
    with db.driver.session() as session:
        result = session.run("RETURN 1 AS result")
        record = result.single()

        print(f"Cypher result: {record['result']}")


if __name__ == "__main__":
    main()