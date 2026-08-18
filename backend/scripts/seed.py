from app.db.connection import db


def seed_vendors() -> None:
    vendors = [
        {
            "id": "vendor-microsoft",
            "name": "Microsoft",
        },
        {
            "id": "vendor-google",
            "name": "Google",
        },
        {
            "id": "vendor-cisco",
            "name": "Cisco",
        },
        {
            "id": "vendor-adobe",
            "name": "Adobe",
        },
    ]

    query = """
    UNWIND $vendors AS vendor
    MERGE (v:Vendor {id: vendor.id})
    SET v.name = vendor.name
    """

    with db.driver.session() as session:
        session.run(query, vendors=vendors)


def seed_products() -> None:
    products = [
        {
            "id": "product-windows-server",
            "name": "Windows Server",
            "category": "Operating System",
            "vendor_id": "vendor-microsoft",
        },
        {
            "id": "product-edge",
            "name": "Microsoft Edge",
            "category": "Web Browser",
            "vendor_id": "vendor-microsoft",
        },
        {
            "id": "product-chrome",
            "name": "Google Chrome",
            "category": "Web Browser",
            "vendor_id": "vendor-google",
        },
        {
            "id": "product-ios-xe",
            "name": "Cisco IOS XE",
            "category": "Network Operating System",
            "vendor_id": "vendor-cisco",
        },
        {
            "id": "product-acrobat",
            "name": "Adobe Acrobat",
            "category": "Document Software",
            "vendor_id": "vendor-adobe",
        },
        {
            "id": "product-reader",
            "name": "Adobe Acrobat Reader",
            "category": "Document Software",
            "vendor_id": "vendor-adobe",
        },
    ]

    query = """
    UNWIND $products AS product
    MERGE (p:Product {id: product.id})
    SET
        p.name = product.name,
        p.category = product.category

    WITH p, product
    MATCH (v:Vendor {id: product.vendor_id})
    MERGE (v)-[:PRODUCES]->(p)
    """

    with db.driver.session() as session:
        session.run(query, products=products)


def seed_vulnerabilities() -> None:
    vulnerabilities = [
        {
            "id": "CVE-2026-1001",
            "title": "Improper Input Validation in Windows Server",
            "severity": "Critical",
            "description": (
                "A crafted network request may allow an attacker "
                "to execute unintended operations."
            ),
            "product_id": "product-windows-server",
        },
        {
            "id": "CVE-2026-1002",
            "title": "Cross-Site Scripting in Microsoft Edge",
            "severity": "High",
            "description": (
                "A malicious web page may execute attacker-controlled "
                "script in the browser context."
            ),
            "product_id": "product-edge",
        },
        {
            "id": "CVE-2026-1003",
            "title": "Memory Handling Vulnerability in Google Chrome",
            "severity": "High",
            "description": (
                "A specially crafted web page may trigger "
                "unsafe memory operations."
            ),
            "product_id": "product-chrome",
        },
        {
            "id": "CVE-2026-1004",
            "title": "Command Injection in Cisco IOS XE",
            "severity": "Critical",
            "description": (
                "An authenticated attacker may execute unintended "
                "commands through crafted input."
            ),
            "product_id": "product-ios-xe",
        },
        {
            "id": "CVE-2026-1005",
            "title": "Path Traversal in Adobe Acrobat",
            "severity": "High",
            "description": (
                "A crafted document may cause unauthorized "
                "file path access."
            ),
            "product_id": "product-acrobat",
        },
        {
            "id": "CVE-2026-1006",
            "title": "Memory Corruption in Adobe Acrobat Reader",
            "severity": "Critical",
            "description": (
                "A malicious document may trigger memory corruption "
                "and potentially arbitrary code execution."
            ),
            "product_id": "product-reader",
        },
        {
            "id": "CVE-2026-1007",
            "title": "Improper Input Validation in Windows Server",
            "severity": "High",
            "description": (
                "Insufficient validation of externally supplied values "
                "may enable unexpected application behavior."
            ),
            "product_id": "product-windows-server",
        },
        {
            "id": "CVE-2026-1008",
            "title": "Cross-Site Scripting in Google Chrome",
            "severity": "Medium",
            "description": (
                "Improper handling of web content may allow "
                "attacker-controlled script execution."
            ),
            "product_id": "product-chrome",
        },
    ]

    query = """
    UNWIND $vulnerabilities AS vulnerability
    MERGE (v:Vulnerability {id: vulnerability.id})
    SET
        v.title = vulnerability.title,
        v.severity = vulnerability.severity,
        v.description = vulnerability.description

    WITH v, vulnerability
    MATCH (p:Product {id: vulnerability.product_id})
    MERGE (p)-[:AFFECTED_BY]->(v)
    """

    with db.driver.session() as session:
        session.run(query, vulnerabilities=vulnerabilities)


def seed_weaknesses() -> None:
    weaknesses = [
        {
            "id": "CWE-79",
            "name": "Cross-Site Scripting",
            "description": (
                "Improper neutralization of user-controllable "
                "input in web content."
            ),
        },
        {
            "id": "CWE-22",
            "name": "Path Traversal",
            "description": (
                "Improper limitation of a pathname to a restricted directory."
            ),
        },
        {
            "id": "CWE-78",
            "name": "OS Command Injection",
            "description": (
                "Improper neutralization of special elements "
                "used in an operating system command."
            ),
        },
        {
            "id": "CWE-20",
            "name": "Improper Input Validation",
            "description": (
                "The software does not properly validate "
                "input before processing it."
            ),
        },
        {
            "id": "CWE-125",
            "name": "Out-of-Bounds Read",
            "description": (
                "The software reads data past the end or before "
                "the beginning of an allocated memory region."
            ),
        },
        {
            "id": "CWE-787",
            "name": "Out-of-Bounds Write",
            "description": (
                "The software writes data past the end or before "
                "the beginning of an allocated memory region."
            ),
        },
    ]

    query = """
    UNWIND $weaknesses AS weakness
    MERGE (w:Weakness {id: weakness.id})
    SET
        w.name = weakness.name,
        w.description = weakness.description
    """

    with db.driver.session() as session:
        session.run(query, weaknesses=weaknesses)


def link_vulnerabilities_to_weaknesses() -> None:
    vulnerability_weaknesses = [
        {
            "vulnerability_id": "CVE-2026-1001",
            "weakness_id": "CWE-20",
        },
        {
            "vulnerability_id": "CVE-2026-1002",
            "weakness_id": "CWE-79",
        },
        {
            "vulnerability_id": "CVE-2026-1003",
            "weakness_id": "CWE-125",
        },
        {
            "vulnerability_id": "CVE-2026-1004",
            "weakness_id": "CWE-78",
        },
        {
            "vulnerability_id": "CVE-2026-1005",
            "weakness_id": "CWE-22",
        },
        {
            "vulnerability_id": "CVE-2026-1006",
            "weakness_id": "CWE-787",
        },
        {
            "vulnerability_id": "CVE-2026-1007",
            "weakness_id": "CWE-20",
        },
        {
            "vulnerability_id": "CVE-2026-1008",
            "weakness_id": "CWE-79",
        },
    ]

    query = """
    UNWIND $relationships AS relationship
    MATCH (v:Vulnerability {id: relationship.vulnerability_id})
    MATCH (w:Weakness {id: relationship.weakness_id})
    MERGE (v)-[:HAS_WEAKNESS]->(w)
    """

    with db.driver.session() as session:
        session.run(
            query,
            relationships=vulnerability_weaknesses,
        )


def seed_attack_techniques() -> None:
    techniques = [
        {
            "id": "T1059",
            "name": "Command and Scripting Interpreter",
            "description": (
                "Execution through command interpreters or scripting environments."
            ),
        },
        {
            "id": "T1189",
            "name": "Drive-by Compromise",
            "description": (
                "Compromise initiated through a user visiting a malicious website."
            ),
        },
        {
            "id": "T1203",
            "name": "Exploitation for Client Execution",
            "description": (
                "Exploitation of a client-side software vulnerability."
            ),
        },
        {
            "id": "T1190",
            "name": "Exploit Public-Facing Application",
            "description": (
                "Exploitation of vulnerabilities in externally accessible applications."
            ),
        },
        {
            "id": "T1005",
            "name": "Data from Local System",
            "description": (
                "Collection of data from local systems after gaining access."
            ),
        },
    ]

    query = """
    UNWIND $techniques AS technique
    MERGE (t:AttackTechnique {id: technique.id})
    SET
        t.name = technique.name,
        t.description = technique.description
    """

    with db.driver.session() as session:
        session.run(query, techniques=techniques)


def link_vulnerabilities_to_attack_techniques() -> None:
    vulnerability_techniques = [
        {
            "vulnerability_id": "CVE-2026-1001",
            "technique_id": "T1190",
        },
        {
            "vulnerability_id": "CVE-2026-1002",
            "technique_id": "T1189",
        },
        {
            "vulnerability_id": "CVE-2026-1003",
            "technique_id": "T1203",
        },
        {
            "vulnerability_id": "CVE-2026-1004",
            "technique_id": "T1059",
        },
        {
            "vulnerability_id": "CVE-2026-1005",
            "technique_id": "T1005",
        },
        {
            "vulnerability_id": "CVE-2026-1006",
            "technique_id": "T1203",
        },
        {
            "vulnerability_id": "CVE-2026-1007",
            "technique_id": "T1190",
        },
        {
            "vulnerability_id": "CVE-2026-1008",
            "technique_id": "T1189",
        },
    ]

    query = """
    UNWIND $relationships AS relationship
    MATCH (v:Vulnerability {id: relationship.vulnerability_id})
    MATCH (t:AttackTechnique {id: relationship.technique_id})
    MERGE (v)-[:ASSOCIATED_WITH]->(t)
    """

    with db.driver.session() as session:
        session.run(
            query,
            relationships=vulnerability_techniques,
        )


def seed_mitigations() -> None:
    mitigations = [
        {
            "id": "MIT-001",
            "name": "Apply Security Updates",
            "description": (
                "Apply vendor-provided security updates and "
                "keep affected software patched."
            ),
        },
        {
            "id": "MIT-002",
            "name": "Validate and Sanitize Input",
            "description": (
                "Validate input against expected formats and "
                "sanitize data before processing."
            ),
        },
        {
            "id": "MIT-003",
            "name": "Enable Web Security Controls",
            "description": (
                "Use appropriate browser and web application "
                "security controls to reduce script execution risks."
            ),
        },
        {
            "id": "MIT-004",
            "name": "Restrict Network Exposure",
            "description": (
                "Limit exposure of externally accessible services "
                "and restrict unnecessary network access."
            ),
        },
        {
            "id": "MIT-005",
            "name": "Use Memory-Safe Handling",
            "description": (
                "Apply secure memory handling practices and "
                "use updated software versions containing fixes."
            ),
        },
        {
            "id": "MIT-006",
            "name": "Restrict File System Access",
            "description": (
                "Apply least-privilege controls to file and "
                "directory access."
            ),
        },
    ]

    query = """
    UNWIND $mitigations AS mitigation
    MERGE (m:Mitigation {id: mitigation.id})
    SET
        m.name = mitigation.name,
        m.description = mitigation.description
    """

    with db.driver.session() as session:
        session.run(query, mitigations=mitigations)


def link_vulnerabilities_to_mitigations() -> None:
    vulnerability_mitigations = [
        {
            "vulnerability_id": "CVE-2026-1001",
            "mitigation_id": "MIT-001",
        },
        {
            "vulnerability_id": "CVE-2026-1002",
            "mitigation_id": "MIT-003",
        },
        {
            "vulnerability_id": "CVE-2026-1003",
            "mitigation_id": "MIT-005",
        },
        {
            "vulnerability_id": "CVE-2026-1004",
            "mitigation_id": "MIT-004",
        },
        {
            "vulnerability_id": "CVE-2026-1005",
            "mitigation_id": "MIT-006",
        },
        {
            "vulnerability_id": "CVE-2026-1006",
            "mitigation_id": "MIT-005",
        },
        {
            "vulnerability_id": "CVE-2026-1007",
            "mitigation_id": "MIT-002",
        },
        {
            "vulnerability_id": "CVE-2026-1008",
            "mitigation_id": "MIT-003",
        },
    ]

    query = """
    UNWIND $relationships AS relationship
    MATCH (v:Vulnerability {id: relationship.vulnerability_id})
    MATCH (m:Mitigation {id: relationship.mitigation_id})
    MERGE (v)-[:MITIGATED_BY]->(m)
    """

    with db.driver.session() as session:
        session.run(
            query,
            relationships=vulnerability_mitigations,
        )


if __name__ == "__main__":
    seed_vendors()
    print("✅ Vendors seeded.")

    seed_products()
    print("✅ Products seeded.")

    seed_vulnerabilities()
    print("✅ Vulnerabilities seeded.")

    seed_weaknesses()
    print("✅ Weaknesses seeded.")

    link_vulnerabilities_to_weaknesses()
    print("✅ Vulnerability-weakness relationships seeded.")

    seed_attack_techniques()
    print("✅ Attack techniques seeded.")

    link_vulnerabilities_to_attack_techniques()
    print("✅ Vulnerability-technique relationships seeded.")

    seed_mitigations()
    print("✅ Mitigations seeded.")

    link_vulnerabilities_to_mitigations()
    print("✅ Vulnerability-mitigation relationships seeded.")

    db.close()