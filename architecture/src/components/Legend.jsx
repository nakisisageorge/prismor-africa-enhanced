import React from 'react'
import { NODE_CATEGORIES } from './architectureData'

const edgeLegend = [
  { type: 'tool-call', label: 'Tool Call', color: '#79c0ff', dash: '5,5' },
  { type: 'policy-eval', label: 'Policy Eval', color: '#a371f7', dash: '2,2' },
  { type: 'audit', label: 'Audit Log', color: '#d2a8ff', dash: '10,5' },
  { type: 'config', label: 'Config', color: '#8b949e', dash: '0' },
  { type: 'data-flow', label: 'Data Flow', color: '#56d364', dash: '8,4' },
  { type: 'security-check', label: 'Security Check', color: '#ffa657', dash: '3,3' },
  { type: 'mcp', label: 'MCP', color: '#79c0ff', dash: '5,5' },
]

export const Legend = ({ position, onClose }) => {
  const positions = {
    'bottom-left': { bottom: '16px', left: '16px' },
    'bottom-right': { bottom: '16px', right: '16px' },
    'top-left': { top: '60px', left: '16px' },
    'top-right': { top: '60px', right: '16px' },
  }

  const style = positions[position] || positions['bottom-left']

  return (
    <div className="panel" style={{ ...style, maxWidth: '300px' }}>
      <div className="panel-header">
        <span className="panel-title">Legend</span>
        <button className="panel-close" onClick={onClose}>[X]</button>
      </div>
      
      <div className="legend">
        {NODE_CATEGORIES.map(cat => (
          <div key={cat.id} className="legend-item">
            <div className="legend-color" style={{ background: cat.color }} />
            <span>{cat.icon} {cat.label}</span>
          </div>
        ))}
      </div>
      
      <div style={{ marginTop: '16px', paddingTop: '12px', borderTop: '1px solid #30363d' }}>
        <div style={{ fontSize: '11px', fontWeight: 600, color: '#8b949e', marginBottom: '8px', textTransform: 'uppercase' }}>
          Edge Types
        </div>
        <div className="legend" style={{ flexDirection: 'column', gap: '6px' }}>
          {edgeLegend.map(edge => (
            <div key={edge.type} className="legend-item" style={{ flexDirection: 'row', alignItems: 'center' }}>
              <div style={{
                width: '24px',
                height: '3px',
                background: edge.color,
                borderRadius: '2px',
                backgroundImage: edge.dash !== '0' ? `repeating-linear-gradient(90deg, ${edge.color}, ${edge.color} 4px, transparent 4px, transparent 8px)` : 'none',
              }} />
              <span>{edge.label}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}