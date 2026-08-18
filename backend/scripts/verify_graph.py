from app.db.connection import db


def run_count_query(session, label: str) -> int:
    result = session.run(
        f"MATCH (n:{label}) RETURN count(n) AS count"
    )
    record = result.single()
    return record["count"]


def main() -> None:
    node_labels = [
        "Vendor",
        "Product",
        "Vulnerability",
        "Weakness",
        "AttackTechnique",
        "Mitigation",
    ]

    relationship_types = [
        "PRODUCES",
        "AFFECTED_BY",
        "HAS_WEAKNESS",
        "ASSOCIATED_WITH",
        "MITIGATED_BY",
    ]

    with db.driver.session() as session:
        print("=== NODE COUNTS ===")

        for label in node_labels:
            count = run_count_query(session, label)
            print(f"{label}: {count}")

        print("\n=== RELATIONSHIP COUNTS ===")

        for relationship_type in relationship_types:
            result = session.run(
                f"""
                MATCH ()-[r:{relationship_type}]->()
                RETURN count(r) AS count
                """
            )
            record = result.single()
            print(f"{relationship_type}: {record['count']}")

    db.close()


if __name__ == "__main__":
    main()