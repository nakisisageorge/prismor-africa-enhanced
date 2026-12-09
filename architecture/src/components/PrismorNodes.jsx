import React from 'react'
import { Handle, Position } from 'reactflow'

const categoryStyles = {
  ingress: { bg: '#3b1d1d', border: '#f78166', icon: '[WEB]' },
  policy: { bg: '#2d1b3d', border: '#a371f7', icon: '[POL]' },
  enforcement: { bg: '#3d1d1d', border: '#ff7b72', icon: '[SHD]' },
  mcp: { bg: '#1d2d3d', border: '#79c0ff', icon: '[MCP]' },
  security: { bg: '#3d2d1d', border: '#ffa657', icon: '[SEC]' },
  storage: { bg: '#1d3d2d', border: '#d2a8ff', icon: '[DB]' },
  integrations: { bg: '#2d2d2d', border: '#8b949e', icon: '[INT]' },
  dashboard: { bg: '#1d3d1d', border: '#56d364', icon: '[DSH]' },
  'ai-ml': { bg: '#3d1d2d', border: '#f78166', icon: '[AI]' },
}

export const PrismorNodes = {
  prismorNode: ({ data, selected, isConnectable }) => {
    const style = categoryStyles[data.category] || categoryStyles.integrations
    const isTarget = isConnectable && data.category !== 'ingress'
    const isSource = isConnectable && data.category !== 'storage'

    return (
      <div
        className="node-card"
        style={{
          background: style.bg,
          borderColor: style.border,
          opacity: selected ? 1 : 0.9,
          transform: selected ? 'scale(1.02)' : 'scale(1)',
          transition: 'all 0.2s ease',
          boxShadow: selected 
            ? `0 0 0 2px ${style.border}, 0 8px 24px rgba(0,0,0,0.4)`
            : '0 4px 12px rgba(0,0,0,0.3)',
        }}
      >
        {isTarget && (
          <Handle
            type="target"
            position={Position.Left}
            style={{
              background: style.border,
              border: '2px solid #161b22',
              width: 12,
              height: 12,
              borderRadius: '50%',
            }}
          />
        )}
        
        <div className="node-card-header">
          <div className="node-card-icon" style={{ background: style.border }}>
            {style.icon}
          </div>
          <div>
            <div className="node-card-title">{data.label}</div>
            <div className="node-card-subtitle">{data.description}</div>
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

        <div className="node-card-tags">
          {data.tags?.map((tag, i) => (
            <span key={i} className="node-card-tag">{tag}</span>
          ))}
        </div>

        {isSource && (
          <Handle
            type="source"
            position={Position.Right}
            style={{
              background: style.border,
              border: '2px solid #161b22',
              width: 12,
              height: 12,
              borderRadius: '50%',
            }}
          />
        )}
      </div>
    )
  },
}