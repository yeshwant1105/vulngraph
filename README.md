# VulnGraph

### Graph-Based Vulnerability Intelligence Platform

VulnGraph is a graph-based cybersecurity intelligence application that models relationships between vulnerabilities, vendors, products, weaknesses, attack techniques, and mitigations.

The system uses **CognoDB** as the graph database, **FastAPI** for the backend API, and **React + React Flow** for the interactive frontend.

---

## 1. Problem Statement

Traditional vulnerability databases usually present security information as isolated records.

For example, a vulnerability may tell us:

- its severity

- affected product

- affected vendor

- associated weakness

However, security analysis often requires understanding how vulnerabilities are connected.

VulnGraph represents this information as a connected graph so that users can explore relationships between:

**Vulnerability → Product → Vendor**

and

**Vulnerability → Weakness → Attack Technique → Mitigation**

It also allows related vulnerabilities to be discovered through shared weaknesses.

---

## 2. Why a Graph Database?

A graph database is particularly suitable for vulnerability intelligence because cybersecurity data is highly interconnected.

A relational database can represent the same information using multiple tables and JOIN operations, but relationship-heavy queries become increasingly complex as the number of entities and relationships grows.

In VulnGraph, relationships are first-class graph elements.

For example:

```text

Vulnerability

  │

  ├── AFFECTS ──> Product

  │                  │

  │                  └── BELONGS\_TO ──> Vendor

  │

  ├── HAS\_WEAKNESS ──> Weakness

  │                       │

  │                       └── shared with ──> Related Vulnerability

  │

  ├── USES ──> Attack Technique

  │

  └── MITIGATED\_BY ──> Mitigation

```

This makes relationship traversal natural and allows the application to answer questions such as:

- Which vulnerabilities share the same weakness?

- Which attack techniques are associated with a vulnerability?

- Which mitigations apply to a vulnerability?

- Which products and vendors are affected?

- Which vulnerabilities are related through a shared weakness?

---

## 3. Data Model

The VulnGraph graph contains the following primary node types:

| Node | Purpose |

|---|---|

| `Vendor` | Software or technology vendor |

| `Product` | Affected product |

| `Vulnerability` | Security vulnerability / CVE |

| `Weakness` | CWE classification |

| `AttackTechnique` | Associated attack technique |

| `Mitigation` | Security mitigation |

### Graph Model

```mermaid

graph TD

V[Vendor]

P[Product]

C[Vulnerability]

W[Weakness]

T[Attack Technique]

M[Mitigation]

P -->|BELONGS\_TO| V

P -->|AFFECTS| C

C -->|HAS\_WEAKNESS| W

C -->|USES| T

C -->|MITIGATED\_BY| M

C -->|RELATED\_TO| C

```

### Example

```text

Microsoft

│

└── Windows Server

         │

         └── CVE-2026-1001

                 │

                 ├── CWE-20

                 │

                 ├── T1190

                 │

                 └── MIT-001

```

---

## 4. Example Graph Relationships

The seeded dataset contains relationships such as:

```text

CVE-2026-1001

├── Windows Server

├── Microsoft

├── CWE-20: Improper Input Validation

├── T1190: Exploit Public-Facing Application

└── MIT-001: Apply Security Updates

```

Another vulnerability:

```text

CVE-2026-1007

└── CWE-20

```

Because both vulnerabilities share `CWE-20`, VulnGraph can identify them as related.

Example query result:

```text

CVE-2026-1001 <-> CWE-20 <-> CVE-2026-1007

```

---

## 5. Architecture

```text

                ┌─────────────────────┐

                │      React UI       │

                │   React Flow Graph  │

                └──────────┬──────────┘

                           │

                           │ HTTP / REST

                           ▼

                ┌─────────────────────┐

                │      FastAPI        │

                │       Backend       │

                └──────────┬──────────┘

                           │

                           │ Cypher

                           ▼

                ┌─────────────────────┐

                │      CognoDB        │

                │    Graph Database   │

                └─────────────────────┘

```

---

## 6. Technology Stack

### Backend

- Python

- FastAPI

- Uvicorn

- Neo4j Python Driver

- Cypher

- CognoDB

### Frontend

- React

- Vite

- React Flow

- Lucide React

- CSS

---

## 7. Project Structure

```text

vulngraph/

│

├── backend/

│   ├── app/

│   │   ├── api/

│   │   │   └── routes.py

│   │   │

│   │   ├── db/

│   │   │   └── connection.py

│   │   │

│   │   ├── services/

│   │   │   └── graph_service.py

│   │   │

│   │   ├── config.py

│   │   └── main.py

│   │

│   ├── scripts/

│   │   ├── apply_schema.py

│   │   ├── seed.py

│   │   ├── query_graph.py

│   │   ├── test_service.py

│   │   └── verify_graph.py

│   │

│   ├── test_connection.py

│   └── test_query.py

│

└── frontend/

├── src/

│   ├── App.jsx

│   ├── App.css

│   ├── GraphView\.jsx

│   ├── index.css

│   └── main.jsx

│

├── package.json

└── vite.config.js

```

---

# 8. Database Setup

VulnGraph uses a CognoDB graph database.

Create an instance in CognoDB and obtain the connection URI and credentials.

The connection URI follows this format:

```text

bolt+s://<database-host>

```

Configure the backend environment variables in:

```text

backend/.env

```

Example:

```env

COGNODB_URI=bolt+s://your-database-host

COGNODB_USERNAME=cognodb

COGNODB_PASSWORD=your-password

```

> Never commit `.env` to GitHub.

The project already contains `.env.example` for documenting required environment variables.

---

# 9. Backend Setup

Open a terminal:

```bash

cd ~/Desktop/vulngraph/backend

```

Activate the virtual environment:

```bash

source .venv/bin/activate

```

Install dependencies if required:

```bash

pip install fastapi uvicorn neo4j python-dotenv

```

---

## 10. Apply Graph Schema

From the `backend` directory:

```bash

python -m scripts.apply_schema

```

Expected output:

```text

✅ Applied 6 schema statements.

```

---

## 11. Seed the Database

Run:

```bash

python -m scripts.seed

```

The seed process creates:

- Vendors

- Products

- Vulnerabilities

- Weaknesses

- Vulnerability-weakness relationships

- Attack techniques

- Vulnerability-technique relationships

- Mitigations

- Vulnerability-mitigation relationships

Expected output includes:

```text

✅ Vendors seeded.

✅ Products seeded.

✅ Vulnerabilities seeded.

✅ Weaknesses seeded.

✅ Vulnerability-weakness relationships seeded.

✅ Attack techniques seeded.

✅ Vulnerability-technique relationships seeded.

✅ Mitigations seeded.

✅ Vulnerability-mitigation relationships seeded.

```

---

# 12. Verify the Graph

Run:

```bash

python -m scripts.verify_graph

```

The project also contains service-level testing:

```bash

python -m scripts.test_service

```

The test service verifies:

- vendors

- vulnerabilities

- individual vulnerability details

- weaknesses

- attack techniques

- mitigations

- related vulnerabilities

---

# 13. Start the Backend

From:

```text

backend/

```

run:

```bash

uvicorn app.main:app --reload

```

The API will be available at:

```text

http://127.0.0.1:8000

```

Health check:

```bash

curl http://127.0.0.1:8000/health

```

Expected:

```json

{

"status": "ok",

"service": "VulnGraph API"

}

```

---

# 14. API Endpoints

The current backend exposes:

| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/health` | API health check |

| GET | `/vendors` | List vendors |

| GET | `/vulnerabilities` | List vulnerabilities |

| GET | `/vulnerabilities/{vulnerability_id}` | Get vulnerability details |

| GET | `/vulnerabilities/{vulnerability_id}/related` | Find related vulnerabilities |

---

## 15. Example API Request

List vulnerabilities:

```bash

curl http://127.0.0.1:8000/vulnerabilities

```

Example response:

```json

[

{

"id": "CVE-2026-1001",

"title": "Improper Input Validation in Windows Server",

"severity": "Critical",

"vendor": "Microsoft",

"product": "Windows Server",

"weaknesses": ["CWE-20"]

}

]

```

Get a vulnerability:

```bash

curl http://127.0.0.1:8000/vulnerabilities/CVE-2026-1001

```

Find related vulnerabilities:

```bash

curl http://127.0.0.1:8000/vulnerabilities/CVE-2026-1001/related

```

---

# 16. Cypher Query Example

A key graph query identifies vulnerabilities that share a weakness.

Conceptually:

```cypher

MATCH (v1:Vulnerability)-[_WEAKNESS]->(w:Weakness)

  <-[:HAS\_WEAKNESS]-(v2\:Vulnerability)

WHERE v1.id <> v2.id

RETURN

v1.id AS vulnerability\_1,

w\.id AS shared\_weakness,

v2.id AS vulnerability\_2,

v2.severity AS severity

```

Example result:

```text

CVE-2026-1001

↕

CWE-20

↕

CVE-2026-1007

```

This demonstrates why graph traversal is useful for vulnerability intelligence.

---

# 17. Frontend Setup

Open another terminal:

```bash

cd ~/Desktop/vulngraph/frontend

```

Install dependencies:

```bash

npm install

```

Start the development server:

```bash

npm run dev

```

The frontend will be available at:

```text

http://localhost:5173

```

---

# 18. Frontend Features

The current UI provides:

### Vulnerability Search

Search vulnerabilities by identifiers and related information.

### Severity Filtering

Filter vulnerabilities by:

- Critical

- High

- Medium

### Vendor Filtering

Filter vulnerabilities by vendor.

### Vulnerability Details

Selecting a vulnerability displays:

- CVE identifier

- Severity

- Product

- Vendor

- Weaknesses

- Attack techniques

- Mitigations

- Related vulnerabilities

### Interactive Graph

The graph visualization represents relationships between:

- Vulnerabilities

- Products

- Weaknesses

- Attack techniques

- Mitigations

- Related vulnerabilities

Nodes can be moved and the graph can be zoomed/panned.

---

**# 19. Screenshots

The following screenshots demonstrate the main functionality of the VulnGraph application.

Dashboard

The main dashboard provides vulnerability search, severity filtering, vendor filtering, and the vulnerability list.



Vulnerability Details

Selecting a vulnerability displays its severity, affected product, weakness, attack technique, mitigation, and related vulnerability information.



Relationship Graph

The graph view visualizes relationships between vulnerabilities and related security entities. The demonstration graph includes relationships such as:

CVE-2026-1001
      │
      ▼
   CWE-20
      │
      ▼
CVE-2026-1007



Note: The screenshots use the project's seeded demonstration dataset.

20. Example Vulnerability**

### CVE-2026-1006

**Severity:** Critical

**Product:**

```text

Adobe Acrobat Reader

```

**Weakness:**

```text

CWE-787 — Out-of-Bounds Write

```

**Attack Technique:**

```text

T1203 — Exploitation for Client Execution

```

**Mitigation:**

```text

MIT-005 — Use Memory-Safe Handling

```

The frontend displays these relationships as an interactive graph.

---

# 21. Security Considerations

Credentials are stored through environment variables rather than hard-coded in application source code.

The `.env` file should never be committed to version control.

Recommended:

```text

.env

```

should remain local, while:

```text

.env.example

```

can be committed with placeholder values.

---

# 22. Current Dataset

The demonstration dataset currently contains vulnerabilities from vendors including:

- Microsoft

- Google

- Cisco

- Adobe

The dataset includes vulnerability relationships involving:

- Windows Server

- Microsoft Edge

- Google Chrome

- Cisco IOS XE

- Adobe Acrobat

- Adobe Acrobat Reader

---

# 23. Future Improvements

Potential extensions include:

- CVE/NVD data ingestion

- Automated vulnerability updates

- CVSS score visualization

- More advanced graph traversal

- Attack-path analysis

- Vendor/product dependency analysis

- Risk scoring

- Authentication and role-based access

- Graph analytics

- Vulnerability trend dashboards

- Exportable security reports

- Production deployment

---

# 24. Running the Complete Application

### Terminal 1 — Backend

```bash

cd ~/Desktop/vulngraph/backend

source .venv/bin/activate

uvicorn app.main:app --reload

```

### Terminal 2 — Frontend

```bash

cd ~/Desktop/vulngraph/frontend

npm run dev

```

Then open:

```text

http://localhost:5173

```

---

# 25. Project Status

VulnGraph currently demonstrates:

- Graph database connectivity

- Graph schema

- Seeded cybersecurity data

- Vulnerability relationships

- FastAPI REST API

- API-to-CognoDB integration

- React frontend

- Interactive vulnerability visualization

- Related vulnerability discovery

- Search and filtering

- Graph-based relationship exploration

---

## Author

**Yeshwant Chintakindi**

VulnGraph — Graph-Based Vulnerability Intelligence