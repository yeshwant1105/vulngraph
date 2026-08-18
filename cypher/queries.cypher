// ============================================================
// 1. Multi-hop traversal:
// Vendor -> Product -> Vulnerability -> Weakness
// ============================================================

MATCH (vendor:Vendor)-[:PRODUCES]->(product:Product)
      -[:AFFECTED_BY]->(vulnerability:Vulnerability)
      -[:HAS_WEAKNESS]->(weakness:Weakness)
RETURN
    vendor.name AS vendor,
    product.name AS product,
    vulnerability.id AS vulnerability,
    vulnerability.severity AS severity,
    weakness.id AS weakness
ORDER BY vendor.name, vulnerability.id;


// ============================================================
// 2. Find vulnerabilities sharing a weakness
// This is a graph-oriented relationship traversal.
// ============================================================

MATCH (source:Vulnerability {id: $vulnerability_id})
      -[:HAS_WEAKNESS]->(weakness:Weakness)
      <-[:HAS_WEAKNESS]-(related:Vulnerability)
WHERE source <> related
RETURN
    source.id AS source_vulnerability,
    weakness.id AS shared_weakness,
    related.id AS related_vulnerability,
    related.severity AS related_severity
ORDER BY related.id;


// ============================================================
// 3. Vulnerability -> Attack Technique -> Mitigation
// ============================================================

MATCH (vulnerability:Vulnerability)
      -[:ASSOCIATED_WITH]->(technique:AttackTechnique)
MATCH (vulnerability)
      -[:MITIGATED_BY]->(mitigation:Mitigation)
RETURN
    vulnerability.id AS vulnerability,
    vulnerability.severity AS severity,
    technique.id AS technique,
    technique.name AS technique_name,
    mitigation.id AS mitigation,
    mitigation.name AS mitigation_name
ORDER BY vulnerability.id;


// ============================================================
// 4. Find all critical vulnerabilities affecting a vendor's
// products, including their weaknesses and mitigations.
// ============================================================

MATCH (vendor:Vendor {id: $vendor_id})
      -[:PRODUCES]->(product:Product)
      -[:AFFECTED_BY]->(vulnerability:Vulnerability)
MATCH (vulnerability)-[:HAS_WEAKNESS]->(weakness:Weakness)
MATCH (vulnerability)-[:MITIGATED_BY]->(mitigation:Mitigation)
WHERE vulnerability.severity = "Critical"
RETURN
    vendor.name AS vendor,
    product.name AS product,
    vulnerability.id AS vulnerability,
    weakness.id AS weakness,
    mitigation.name AS mitigation
ORDER BY vulnerability.id;