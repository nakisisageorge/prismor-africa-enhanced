import React from 'react'

export const ViewPanel = ({ node, edge, onClose }) => {
  if (node) {
    const data = node.data
    const style = {
      ingress: { color: '#f78166' },
      policy: { color: '#a371f7' },
      enforcement: { color: '#ff7b72' },
      mcp: { color: '#79c0ff' },
      security: { color: '#ffa657' },
      storage: { color: '#d2a8ff' },
      integrations: { color: '#8b949e' },
      dashboard: { color: '#56d364' },
      'ai-ml': { color: '#f78166' },
    }
    const catStyle = style[data.category] || style.integrations

    return (
      <div className="panel" style={{ 
        position: 'absolute', 
        right: '16px', 
        top: '80px', 
        width: '320px',
        maxWidth: '320px',
        borderLeft: `3px solid ${catStyle.color}`,
      }}>
        <div className="panel-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ 
              width: '24px', 
              height: '24px', 
              borderRadius: '6px', 
              background: catStyle.color,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '12px',
            }}>
              [+]
            </div>
            <span className="panel-title">{data.label}</span>
          </div>
          <button className="panel-close" onClick={onClose}>✕</button>
        </div>
        
        <div style={{ marginBottom: '12px' }}>
          <div style={{ fontSize: '12px', color: '#8b949e', marginBottom: '4px' }}>
            Category: {data.category}
          </div>
          <div style={{ fontSize: '13px', color: '#e6edf3', lineHeight: 1.5 }}>
            {data.description}
          </div>
        </div>

        <div className="node-card-stats">
          <div className="node-card-stat">
            <span className="node-card-stat-value">{data.metrics?.latency || 'N/A'}</span>
            <span className="node-card-stat-label">Latency</span>
          </div>
          <div className="node-card-stat">
            <span className="node-card-stat-value">{data.metrics?.throughput || 'N/A'}</span>
            <span className="node-card-stat-label">Throughput</span>
          </div>
        </div>

        {data.tags && data.tags.length > 0 && (
          <div className="node-card-tags">
            {data.tags.map((tag, i) => (
              <span key={i} className="node-card-tag">{tag}</span>
            ))}
          </div>
        )}
      </div>
    )
  }

  if (edge) {
    const edgeStyles = {
      'tool-call': { color: '#79c0ff', label: 'Tool Call' },
      'policy-eval': { color: '#a371f7', label: 'Policy Evaluation' },
      'audit': { color: '#d2a8ff', label: 'Audit Log' },
      'config': { color: '#8b949e', label: 'Configuration' },
      'data-flow': { color: '#56d364', label: 'Data Flow' },
      'security-check': { color: '#ffa657', label: 'Security Check' },
      'mcp': { color: '#79c0ff', label: 'MCP Protocol' },
    }
    const eStyle = edgeStyles[edge.data?.type] || edgeStyles['data-flow']

    return (
      <div className="panel" style={{ 
        position: 'absolute', 
        right: '16px', 
        top: '80px', 
        width: '320px',
        maxWidth: '320px',
        borderLeft: `3px solid ${eStyle.color}`,
      }}>
        <div className="panel-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ 
              width: '24px', 
              height: '24px', 
              borderRadius: '6px', 
              background: eStyle.color,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '12px',
            }}>
              ->
            </div>
            <span className="panel-title">{eStyle.label}</span>
          </div>
          <button className="panel-close" onClick={onClose}>✕</button>
        </div>
        
        <div style={{ marginBottom: '12px' }}>
          <div style={{ fontSize: '12px', color: '#8b949e' }}>
            {edge.source} → {edge.target}
          </div>
        </div>

        <div className="edge-info">
          <strong>Type:</strong> {edge.data?.type || 'data-flow'}<br/>
          <strong>Protocol:</strong> {edge.data?.protocol || 'Internal'}<br/>
          <strong>Description:</strong> {edge.data?.description || 'Data flow between components'}
        </div>
      </div>
    )
  }

  return null
}