from app.services.graph_service import (
    get_vulnerabilities,
    get_vulnerability,
    get_related_vulnerabilities,
    get_vendors,
)


def main() -> None:
    print("=== VENDORS ===")
    vendors = get_vendors()

    for vendor in vendors:
        print(f"{vendor['id']} | {vendor['name']}")

    print("\n=== VULNERABILITIES ===")
    vulnerabilities = get_vulnerabilities()

    for vulnerability in vulnerabilities:
        print(
            f"{vulnerability['id']} | "
            f"{vulnerability['severity']} | "
            f"{vulnerability['vendor']} | "
            f"{vulnerability['product']}"
        )

    print("\n=== SINGLE VULNERABILITY ===")
    vulnerability = get_vulnerability("CVE-2026-1001")

    if vulnerability:
        print(f"ID: {vulnerability['id']}")
        print(f"Title: {vulnerability['title']}")
        print(f"Severity: {vulnerability['severity']}")
        print(f"Weaknesses: {vulnerability['weaknesses']}")
        print(f"Attack techniques: {vulnerability['attack_techniques']}")
        print(f"Mitigations: {vulnerability['mitigations']}")

    print("\n=== RELATED VULNERABILITIES ===")
    related = get_related_vulnerabilities("CVE-2026-1001")

    for item in related:
        print(
            f"{item['id']} | "
            f"{item['severity']} | "
            f"shared weakness: {item['shared_weakness']}"
        )


if __name__ == "__main__":
    main()