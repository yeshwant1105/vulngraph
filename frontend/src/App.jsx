import { useEffect, useState } from "react";

import {
  AlertTriangle,
  Search,
  Shield,
  Server,
  Network,
  Wrench,
  ChevronRight,
} from "lucide-react";

import GraphView from "./GraphView";

import "./App.css";


const API_BASE_URL = "http://127.0.0.1:8000";


function App() {
  const [vulnerabilities, setVulnerabilities] = useState([]);
  const [selectedVulnerability, setSelectedVulnerability] =
    useState(null);

  const [relatedVulnerabilities, setRelatedVulnerabilities] =
    useState([]);

  const [search, setSearch] = useState("");
  const [severity, setSeverity] = useState("");
  const [vendor, setVendor] = useState("");

  const [vendors, setVendors] = useState([]);

  const [loading, setLoading] = useState(true);
  const [detailLoading, setDetailLoading] = useState(false);

  const [error, setError] = useState("");


  useEffect(() => {
    fetchVendors();
  }, []);


  useEffect(() => {
    fetchVulnerabilities();
  }, [severity, vendor]);


  async function fetchVendors() {
    try {
      const response = await fetch(
        `${API_BASE_URL}/vendors`
      );

      if (!response.ok) {
        throw new Error("Failed to load vendors");
      }

      const data = await response.json();

      setVendors(data);
    } catch (err) {
      setError(err.message);
    }
  }


  async function fetchVulnerabilities() {
    try {
      setLoading(true);
      setError("");

      const params = new URLSearchParams();

      if (severity) {
        params.append("severity", severity);
      }

      if (vendor) {
        params.append("vendor_id", vendor);
      }

      const queryString = params.toString();

      const url = queryString
        ? `${API_BASE_URL}/vulnerabilities?${queryString}`
        : `${API_BASE_URL}/vulnerabilities`;

      const response = await fetch(url);

      if (!response.ok) {
        throw new Error(
          "Failed to load vulnerabilities"
        );
      }

      const data = await response.json();

      setVulnerabilities(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }


  async function selectVulnerability(id) {
    try {
      setDetailLoading(true);
      setError("");

      const [
        detailResponse,
        relatedResponse,
      ] = await Promise.all([
        fetch(
          `${API_BASE_URL}/vulnerabilities/${id}`
        ),

        fetch(
          `${API_BASE_URL}/vulnerabilities/${id}/related`
        ),
      ]);


      if (!detailResponse.ok) {
        throw new Error(
          "Failed to load vulnerability details"
        );
      }


      if (!relatedResponse.ok) {
        throw new Error(
          "Failed to load related vulnerabilities"
        );
      }


      const detail =
        await detailResponse.json();

      const related =
        await relatedResponse.json();


      setSelectedVulnerability(detail);

      setRelatedVulnerabilities(related);

    } catch (err) {
      setError(err.message);
    } finally {
      setDetailLoading(false);
    }
  }


  const filteredVulnerabilities =
    vulnerabilities.filter((item) => {
      const query = search.toLowerCase();

      return (
        item.id.toLowerCase().includes(query) ||
        item.title.toLowerCase().includes(query) ||
        item.product.toLowerCase().includes(query) ||
        item.vendor.toLowerCase().includes(query)
      );
    });


  return (
    <div className="app">

      {/* HEADER */}

      <header className="topbar">

        <div className="brand">

          <div className="brand-icon">
            <Shield size={22} />
          </div>

          <div>
            <h1>VulnGraph</h1>

            <p>
              Graph-based vulnerability intelligence
            </p>
          </div>

        </div>


        <div className="status">

          <span className="status-dot" />

          CognoDB Connected

        </div>

      </header>


      {/* MAIN */}

      <main className="container">


        {/* HERO */}

        <section className="hero">

          <div>

            <p className="eyebrow">
              SECURITY INTELLIGENCE
            </p>

            <h2>
              Explore vulnerability relationships
            </h2>

            <p className="hero-text">
              Navigate vulnerabilities, affected
              products, weaknesses, attack techniques,
              and mitigations through a connected graph.
            </p>

          </div>

        </section>


        {/* FILTERS */}

        <section className="filters">

          <div className="search-box">

            <Search size={18} />

            <input
              type="text"
              placeholder="Search CVE, product, vendor..."
              value={search}
              onChange={(event) =>
                setSearch(event.target.value)
              }
            />

          </div>


          <select
            value={severity}
            onChange={(event) =>
              setSeverity(event.target.value)
            }
          >

            <option value="">
              All severities
            </option>

            <option value="Critical">
              Critical
            </option>

            <option value="High">
              High
            </option>

            <option value="Medium">
              Medium
            </option>

            <option value="Low">
              Low
            </option>

          </select>


          <select
            value={vendor}
            onChange={(event) =>
              setVendor(event.target.value)
            }
          >

            <option value="">
              All vendors
            </option>

            {vendors.map((item) => (
              <option
                key={item.id}
                value={item.id}
              >
                {item.name}
              </option>
            ))}

          </select>

        </section>


        {/* ERROR */}

        {error && (

          <div className="error">

            <AlertTriangle size={18} />

            {error}

          </div>

        )}


        {/* CONTENT */}

        <section className="content-grid">


          {/* VULNERABILITY LIST */}

          <div className="panel">

            <div className="panel-header">

              <div>

                <p className="eyebrow">
                  VULNERABILITIES
                </p>

                <h3>
                  {filteredVulnerabilities.length}{" "}
                  vulnerabilities
                </h3>

              </div>

            </div>


            {loading ? (

              <div className="empty-state">
                Loading vulnerabilities...
              </div>

            ) : filteredVulnerabilities.length === 0 ? (

              <div className="empty-state">
                No vulnerabilities match your search.
              </div>

            ) : (

              <div className="vulnerability-list">

                {filteredVulnerabilities.map(
                  (item) => (

                    <button
                      className={`vulnerability-row ${
                        selectedVulnerability?.id ===
                        item.id
                          ? "selected"
                          : ""
                      }`}
                      key={item.id}
                      onClick={() =>
                        selectVulnerability(item.id)
                      }
                    >

                      <div className="severity-indicator">

                        <span
                          className={`severity ${item.severity.toLowerCase()}`}
                        >
                          {item.severity}
                        </span>

                      </div>


                      <div className="vulnerability-main">

                        <strong>
                          {item.id}
                        </strong>

                        <span>
                          {item.title}
                        </span>

                        <small>
                          {item.vendor} ·{" "}
                          {item.product}
                        </small>

                      </div>


                      <ChevronRight size={18} />

                    </button>

                  )
                )}

              </div>

            )}

          </div>


          {/* DETAILS */}

          <div className="panel details-panel">


            {!selectedVulnerability ? (

              <div className="empty-details">

                <Network size={42} />

                <h3>
                  Select a vulnerability
                </h3>

                <p>
                  Choose a vulnerability to explore
                  its graph relationships.
                </p>

              </div>


            ) : detailLoading ? (

              <div className="empty-state">
                Loading details...
              </div>


            ) : (

              <>


                {/* DETAIL HEADER */}

                <div className="detail-header">

                  <div>

                    <p className="eyebrow">
                      VULNERABILITY
                    </p>

                    <h2>
                      {selectedVulnerability.id}
                    </h2>

                    <p>
                      {selectedVulnerability.title}
                    </p>

                  </div>


                  <span
                    className={`severity ${selectedVulnerability.severity.toLowerCase()}`}
                  >
                    {selectedVulnerability.severity}
                  </span>

                </div>


                {/* PRODUCT */}

                <div className="detail-section">

                  <h4>
                    Product
                  </h4>


                  <div className="entity-card">

                    <Server size={20} />

                    <div>

                      <strong>
                        {selectedVulnerability.product}
                      </strong>

                      <span>
                        {selectedVulnerability.vendor}
                      </span>

                    </div>

                  </div>

                </div>


                {/* WEAKNESSES */}

                <div className="detail-section">

                  <h4>
                    Weaknesses
                  </h4>


                  <div className="tag-list">

                    {selectedVulnerability.weaknesses.map(
                      (item) => (

                        <span
                          className="tag"
                          key={item.id}
                        >
                          {item.id} · {item.name}
                        </span>

                      )
                    )}

                  </div>

                </div>


                {/* ATTACK TECHNIQUES */}

                <div className="detail-section">

                  <h4>
                    Attack Techniques
                  </h4>


                  <div className="tag-list">

                    {selectedVulnerability.attack_techniques.map(
                      (item) => (

                        <span
                          className="tag"
                          key={item.id}
                        >
                          {item.id} · {item.name}
                        </span>

                      )
                    )}

                  </div>

                </div>


                {/* MITIGATIONS */}

                <div className="detail-section">

                  <h4>
                    Mitigations
                  </h4>


                  <div className="mitigation-list">

                    {selectedVulnerability.mitigations.map(
                      (item) => (

                        <div
                          className="mitigation-card"
                          key={item.id}
                        >

                          <Wrench size={18} />

                          <div>

                            <strong>
                              {item.name}
                            </strong>

                            <span>
                              {item.id}
                            </span>

                          </div>

                        </div>

                      )
                    )}

                  </div>

                </div>


                {/* RELATED VULNERABILITIES */}

                <div className="detail-section">

                  <h4>
                    Related Vulnerabilities
                  </h4>


                  {relatedVulnerabilities.length ===
                  0 ? (

                    <p className="muted">
                      No related vulnerabilities found.
                    </p>

                  ) : (

                    <div className="related-list">

                      {relatedVulnerabilities.map(
                        (item) => (

                          <button
                            key={item.id}
                            className="related-row"
                            onClick={() =>
                              selectVulnerability(
                                item.id
                              )
                            }
                          >

                            <div>

                              <strong>
                                {item.id}
                              </strong>

                              <span>
                                {item.title}
                              </span>

                            </div>


                            <span
                              className={`severity ${item.severity.toLowerCase()}`}
                            >
                              {item.severity}
                            </span>

                          </button>

                        )
                      )}

                    </div>

                  )}

                </div>


                {/* GRAPH */}

                <div className="detail-section graph-section">

                  <h4>
                    Relationship Graph
                  </h4>


                  <GraphView
                    vulnerability={
                      selectedVulnerability
                    }
                    relatedVulnerabilities={
                      relatedVulnerabilities
                    }
                  />

                </div>


              </>

            )}

          </div>

        </section>

      </main>

    </div>
  );
}


export default App;