import React from 'react'

export const Sidebar = ({ nodes, edges, selectedNode, selectedEdge, onClose }) => {
  const categories = [...new Set(nodes.map(n => n.data.category))]
  
  const categoryNodes = categories.map(cat => ({
    category: cat,
    nodes: nodes.filter(n => n.data.category === cat),
    count: nodes.filter(n => n.data.category === cat).length,
  }))

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <span className="sidebar-title">Architecture Explorer</span>
        <button className="panel-close" onClick={onClose}>[X]</button>
      </div>
      <div className="sidebar-content">
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-card-value">{nodes.length}</div>
            <div className="stat-card-label">Components</div>
          </div>
          <div className="stat-card">
            <div className="stat-card-value">{edges.length}</div>
            <div className="stat-card-label">Connections</div>
          </div>
          <div className="stat-card">
            <div className="stat-card-value">{categories.length}</div>
            <div className="stat-card-label">Categories</div>
          </div>
          <div className="stat-card">
            <div className="stat-card-value">
              {edges.filter(e => e.data.type === 'security-check').length}
            </div>
            <div className="stat-card-label">Security Checks</div>
          </div>
        </div>

        <div className="sidebar-section">
          <div className="sidebar-section-title">Components by Category</div>
          {categoryNodes.map(({ category, nodes: catNodes, count }) => (
            <details key={category} defaultOpen>
              <summary style={{ cursor: 'pointer', marginBottom: '8px', fontWeight: 600, color: '#f0f6fc' }}>
                {category} ({count})
              </summary>
              <div style={{ marginLeft: '8px', marginTop: '8px' }}>
                {catNodes.map(node => (
                  <div 
                    key={node.id}
                    className="sidebar-item"
                    style={{ 
                      background: selectedNode?.id === node.id ? '#238636' : 'transparent',
                      borderRadius: '4px',
                      padding: '6px 8px',
                      margin: '2px -8px',
                    }}
                    onClick={() => window.dispatchEvent(new CustomEvent('select-node', { detail: node }))}
                  >
                    <span className="sidebar-item-name">{node.data.label}</span>
                    <span className="sidebar-item-category">{node.data.category}</span>
                  </div>
                ))}
              </div>
            </details>
          ))}
        </div>
      </div>
    </div>
  )
}