CREATE CONSTRAINT vendor_id_unique IF NOT EXISTS
FOR (v:Vendor)
REQUIRE v.id IS UNIQUE;

CREATE CONSTRAINT product_id_unique IF NOT EXISTS
FOR (p:Product)
REQUIRE p.id IS UNIQUE;

CREATE CONSTRAINT vulnerability_id_unique IF NOT EXISTS
FOR (v:Vulnerability)
REQUIRE v.id IS UNIQUE;

CREATE CONSTRAINT weakness_id_unique IF NOT EXISTS
FOR (w:Weakness)
REQUIRE w.id IS UNIQUE;

CREATE CONSTRAINT technique_id_unique IF NOT EXISTS
FOR (t:AttackTechnique)
REQUIRE t.id IS UNIQUE;

CREATE CONSTRAINT mitigation_id_unique IF NOT EXISTS
FOR (m:Mitigation)
REQUIRE m.id IS UNIQUE;