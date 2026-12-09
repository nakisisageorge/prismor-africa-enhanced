import React from 'react'
import { BaseEdge } from 'reactflow'

const edgeCategoryStyles = {
  'tool-call': { color: '#79c0ff', label: 'Tool Call', dash: '5,5' },
  'policy-eval': { color: '#a371f7', label: 'Policy Eval', dash: '2,2' },
  'audit': { color: '#d2a8ff', label: 'Audit Log', dash: '10,5' },
  'config': { color: '#8b949e', label: 'Config', dash: '0' },
  'data-flow': { color: '#56d364', label: 'Data Flow', dash: '8,4' },
  'security-check': { color: '#ffa657', label: 'Security', dash: '3,3' },
  'mcp': { color: '#79c0ff', label: 'MCP', dash: '5,5' },
}

export const PrismorEdges = {
  prismorEdge: ({ id, source, target, data, style, markerEnd }) => {
    const edgeStyle = edgeCategoryStyles[data?.type] || edgeCategoryStyles['data-flow']
    
    return (
      <BaseEdge
        id={id}
        source={source}
        target={target}
        style={{
          ...style,
          stroke: edgeStyle.color,
          strokeWidth: 2,
          strokeDasharray: edgeStyle.dash,
          filter: 'drop-shadow(0 0 2px ' + edgeStyle.color + ')',
        }}
        markerEnd={markerEnd}
        data={data}
      />
    )
  },
}