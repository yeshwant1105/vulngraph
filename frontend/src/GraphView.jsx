import {
  Background,
  Controls,
  MiniMap,
  MarkerType,
  ReactFlow,
} from "@xyflow/react";

import "@xyflow/react/dist/style.css";


function GraphView({
  vulnerability,
  relatedVulnerabilities = [],
}) {
  if (!vulnerability) {
    return null;
  }


  const nodes = [];
  const edges = [];


  // ---------------------------------------------------------
  // NODE STYLES
  // ---------------------------------------------------------

  const nodeStyles = {
    vulnerability: {
      background: "#351c24",
      border: "1px solid #a84b5d",
      color: "#ffb6c0",
      boxShadow: "0 0 24px rgba(168, 75, 93, 0.22)",
    },

    product: {
      background: "#102b43",
      border: "1px solid #3d78a8",
      color: "#9dd2ff",
      boxShadow: "0 0 18px rgba(61, 120, 168, 0.12)",
    },

    weakness: {
      background: "#261d3d",
      border: "1px solid #7055a8",
      color: "#c9b8ff",
      boxShadow: "0 0 18px rgba(112, 85, 168, 0.12)",
    },

    technique: {
      background: "#3a2b17",
      border: "1px solid #a77b3b",
      color: "#ffd28a",
      boxShadow: "0 0 18px rgba(167, 123, 59, 0.12)",
    },

    mitigation: {
      background: "#12352a",
      border: "1px solid #3d9873",
      color: "#9ce8c5",
      boxShadow: "0 0 18px rgba(61, 152, 115, 0.12)",
    },

    related: {
      background: "#332c17",
      border: "1px solid #a18a3d",
      color: "#f2dc8a",
      boxShadow: "0 0 18px rgba(161, 138, 61, 0.12)",
    },
  };


  // ---------------------------------------------------------
  // CREATE NODE
  // ---------------------------------------------------------

  function addNode(
    id,
    label,
    type,
    position
  ) {
    nodes.push({
      id,

      position,

      data: {
        label,
      },

      style: {
        width: 210,

        padding: "14px 16px",

        borderRadius: 12,

        ...nodeStyles[type],

        fontSize: 12,

        fontWeight: 600,

        lineHeight: 1.5,

        textAlign: "center",

        whiteSpace: "pre-line",

        transition:
          "transform 0.15s ease, box-shadow 0.15s ease",
      },

      draggable: true,

      selectable: true,
    });
  }


  // ---------------------------------------------------------
  // CREATE EDGE
  // ---------------------------------------------------------

  function addEdge(
    source,
    target,
    label,
    color
  ) {
    edges.push({
      id: `${source}-${target}`,

      source,

      target,

      type: "smoothstep",

      animated: false,

      label,

      markerEnd: {
        type: MarkerType.ArrowClosed,

        color,
      },

      style: {
        stroke: color,

        strokeWidth: 1.8,
      },

      labelStyle: {
        fill: "#a6b8ca",

        fontSize: 10,

        fontWeight: 700,
      },

      labelBgStyle: {
        fill: "#081522",

        fillOpacity: 0.95,
      },

      labelBgPadding: [
        6,
        3,
      ],

      labelBgBorderRadius: 5,
    });
  }


  // =========================================================
  // MAIN VULNERABILITY
  // =========================================================

  addNode(
    "vulnerability",

    `${vulnerability.id}\n${vulnerability.severity}`,

    "vulnerability",

    {
      x: 400,
      y: 250,
    }
  );


  // =========================================================
  // PRODUCT
  // =========================================================

  addNode(
    "product",

    `${vulnerability.product}\n${vulnerability.vendor}`,

    "product",

    {
      x: 400,
      y: 40,
    }
  );


  addEdge(
    "product",
    "vulnerability",
    "AFFECTS",
    "#4d91c7"
  );


  // =========================================================
  // WEAKNESSES
  // =========================================================

  vulnerability.weaknesses.forEach(
    (weakness, index) => {

      const nodeId =
        `weakness-${index}`;


      addNode(
        nodeId,

        `${weakness.id}\n${weakness.name}`,

        "weakness",

        {
          x: 40,

          y:
            150 +
            index * 130,
        }
      );


      addEdge(
        "vulnerability",

        nodeId,

        "HAS WEAKNESS",

        "#8064b8"
      );
    }
  );


  // =========================================================
  // ATTACK TECHNIQUES
  // =========================================================

  vulnerability.attack_techniques.forEach(
    (technique, index) => {

      const nodeId =
        `technique-${index}`;


      addNode(
        nodeId,

        `${technique.id}\n${technique.name}`,

        "technique",

        {
          x: 730,

          y:
            150 +
            index * 130,
        }
      );


      addEdge(
        "vulnerability",

        nodeId,

        "USES",

        "#b1843f"
      );
    }
  );


  // =========================================================
  // MITIGATIONS
  // =========================================================

  vulnerability.mitigations.forEach(
    (mitigation, index) => {

      const nodeId =
        `mitigation-${index}`;


      addNode(
        nodeId,

        `${mitigation.id}\n${mitigation.name}`,

        "mitigation",

        {
          x: 400,

          y:
            470 +
            index * 130,
        }
      );


      addEdge(
        "vulnerability",

        nodeId,

        "MITIGATED BY",

        "#4b9b77"
      );
    }
  );


  // =========================================================
  // RELATED VULNERABILITIES
  // =========================================================

  relatedVulnerabilities.forEach(
    (related, index) => {

      const nodeId =
        `related-${index}`;


      addNode(
        nodeId,

        `${related.id}\n${related.severity}`,

        "related",

        {
          x: 730,

          y:
            360 +
            index * 130,
        }
      );


      addEdge(
        "vulnerability",

        nodeId,

        "RELATED",

        "#b29b45"
      );
    }
  );


  // =========================================================
  // RENDER
  // =========================================================

  return (
    <div className="graph-container">

      <ReactFlow
        nodes={nodes}

        edges={edges}

        fitView

        fitViewOptions={{
          padding: 0.2,
        }}

        nodesDraggable

        nodesConnectable={false}

        elementsSelectable

        minZoom={0.3}

        maxZoom={1.8}

        colorMode="dark"
      >

        <Background
          color="#1d3148"
          gap={24}
          size={1}
        />

        <Controls />

        <MiniMap
          pannable
          zoomable

          nodeColor={(node) => {

            if (
              node.id ===
              "vulnerability"
            ) {
              return "#a84b5d";
            }

            if (
              node.id ===
              "product"
            ) {
              return "#3d78a8";
            }

            if (
              node.id.startsWith(
                "weakness"
              )
            ) {
              return "#7055a8";
            }

            if (
              node.id.startsWith(
                "technique"
              )
            ) {
              return "#a77b3b";
            }

            if (
              node.id.startsWith(
                "mitigation"
              )
            ) {
              return "#3d9873";
            }

            return "#a18a3d";
          }}
        />

      </ReactFlow>

    </div>
  );
}


export default GraphView;