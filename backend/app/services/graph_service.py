from app.db.connection import db


def get_vulnerabilities(
    severity: str | None = None,
    vendor_id: str | None = None,
) -> list[dict]:
    query = """
    MATCH (vendor:Vendor)-[:PRODUCES]->(product:Product)
          -[:AFFECTED_BY]->(vulnerability:Vulnerability)

    WHERE ($severity IS NULL OR vulnerability.severity = $severity)
      AND ($vendor_id IS NULL OR vendor.id = $vendor_id)

    OPTIONAL MATCH (vulnerability)-[:HAS_WEAKNESS]->(weakness:Weakness)

    RETURN
        vulnerability.id AS id,
        vulnerability.title AS title,
        vulnerability.severity AS severity,
        vulnerability.description AS description,
        vendor.id AS vendor_id,
        vendor.name AS vendor,
        product.id AS product_id,
        product.name AS product,
        collect(DISTINCT weakness.id) AS weaknesses

    ORDER BY vulnerability.id
    """

    with db.driver.session() as session:
        result = session.run(
            query,
            severity=severity,
            vendor_id=vendor_id,
        )

        return [record.data() for record in result]


def get_vulnerability(vulnerability_id: str) -> dict | None:
    query = """
    MATCH (vendor:Vendor)-[:PRODUCES]->(product:Product)
          -[:AFFECTED_BY]->(vulnerability:Vulnerability {
              id: $vulnerability_id
          })

    OPTIONAL MATCH (vulnerability)-[:HAS_WEAKNESS]->(weakness:Weakness)

    OPTIONAL MATCH (vulnerability)
          -[:ASSOCIATED_WITH]->(technique:AttackTechnique)

    OPTIONAL MATCH (vulnerability)
          -[:MITIGATED_BY]->(mitigation:Mitigation)

    RETURN
        vulnerability.id AS id,
        vulnerability.title AS title,
        vulnerability.severity AS severity,
        vulnerability.description AS description,
        vendor.id AS vendor_id,
        vendor.name AS vendor,
        product.id AS product_id,
        product.name AS product,
        collect(DISTINCT weakness {
            .id,
            .name
        }) AS weaknesses,
        collect(DISTINCT technique {
            .id,
            .name
        }) AS attack_techniques,
        collect(DISTINCT mitigation {
            .id,
            .name
        }) AS mitigations
    """

    with db.driver.session() as session:
        result = session.run(
            query,
            vulnerability_id=vulnerability_id,
        )

        record = result.single()

        if record is None:
            return None

        return record.data()


def get_related_vulnerabilities(
    vulnerability_id: str,
) -> list[dict]:
    query = """
    MATCH (source:Vulnerability {id: $vulnerability_id})
          -[:HAS_WEAKNESS]->(weakness:Weakness)
          <-[:HAS_WEAKNESS]-(related:Vulnerability)

    WHERE source <> related

    RETURN DISTINCT
        related.id AS id,
        related.title AS title,
        related.severity AS severity,
        weakness.id AS shared_weakness,
        weakness.name AS shared_weakness_name

    ORDER BY related.id
    """

    with db.driver.session() as session:
        result = session.run(
            query,
            vulnerability_id=vulnerability_id,
        )

        return [record.data() for record in result]


def get_vendors() -> list[dict]:
    query = """
    MATCH (vendor:Vendor)
    RETURN
        vendor.id AS id,
        vendor.name AS name
    ORDER BY vendor.name
    """

    with db.driver.session() as session:
        result = session.run(query)

        return [record.data() for record in result]