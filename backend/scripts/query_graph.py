from app.db.connection import db


def main() -> None:
    query = """
    MATCH (source:Vulnerability {id: "CVE-2026-1001"})
          -[:HAS_WEAKNESS]->(weakness:Weakness)
          <-[:HAS_WEAKNESS]-(related:Vulnerability)

    WHERE source <> related

    RETURN
        source.id AS source_vulnerability,
        weakness.id AS shared_weakness,
        related.id AS related_vulnerability,
        related.severity AS related_severity

    ORDER BY related.id
    """

    with db.driver.session() as session:
        result = session.run(query)

        print("=== VULNERABILITIES SHARING A WEAKNESS ===")

        for record in result:
            print(
                f"{record['source_vulnerability']} "
                f"<-> {record['shared_weakness']} <-> "
                f"{record['related_vulnerability']} "
                f"({record['related_severity']})"
            )

    db.close()


if __name__ == "__main__":
    main()