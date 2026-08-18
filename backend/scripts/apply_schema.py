from pathlib import Path

from app.db.connection import db


def main() -> None:
    schema_path = (
        Path(__file__).resolve().parents[2] / "cypher" / "schema.cypher"
    )

    schema = schema_path.read_text(encoding="utf-8")

    statements = [
        statement.strip()
        for statement in schema.split(";")
        if statement.strip()
    ]

    with db.driver.session() as session:
        for statement in statements:
            session.run(statement)

    print(f"✅ Applied {len(statements)} schema statements.")

    db.close()


if __name__ == "__main__":
    main()