import React, { useState, useCallback, useMemo, useEffect } from 'react'
import {
  ReactFlow,
  Background,
  Controls,
  MiniMap,
  addEdge,
  Connection,
} from 'reactflow'
import 'reactflow/dist/style.css'

import { PrismorNodes } from './PrismorNodes'
import { PrismorEdges } from './PrismorEdges'
import { Sidebar } from './Sidebar'
import { Toolbar } from './Toolbar'
import { Legend } from './Legend'
import { ViewPanel } from './ViewPanel'
import { initialNodes, initialEdges, VIEWS } from './architectureData'

const nodeTypes = {
  ...PrismorNodes,
}

const edgeTypes = {
  ...PrismorEdges,
}

export const ArchitectureView = () => {
  const [nodes, setNodes] = useState(initialNodes)
  const [edges, setEdges] = useState(initialEdges)
  const [selectedNode, setSelectedNode] = useState(null)
  const [selectedEdge, setSelectedEdge] = useState(null)
  const [activeView, setActiveView] = useState('overview')
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [legendOpen, setLegendOpen] = useState(true)

  const onNodesChange = useCallback((changes) => {
    setNodes((nds) => {
      let newNodes = [...nds]
      changes.forEach((change) => {
        if (change.type === 'position') {
          newNodes = newNodes.map((node) =>
            node.id === change.id ? { ...node, position: change.position } : node
          )
        } else if (change.type === 'remove') {
          newNodes = newNodes.filter((node) => node.id !== change.id)
        } else if (change.type === 'add') {
          newNodes = [...newNodes, change.item]
        } else if (change.type === 'replace') {
          newNodes = newNodes.map((node) =>
            node.id === change.id ? change.item : node
          )
        }
      })
      return newNodes
    })
  }, [])

  const onEdgesChange = useCallback((changes) => {
    setEdges((eds) => {
      let newEdges = [...eds]
      changes.forEach((change) => {
        if (change.type === 'remove') {
          newEdges = newEdges.filter((edge) => edge.id !== change.id)
        } else if (change.type === 'add') {
          newEdges = [...newEdges, change.item]
        }
      })
      return newEdges
    })
  }, [])

  const onConnect = useCallback(
    (params) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  )

  const onNodeClick = useCallback(
    (_event, node) => {
      setSelectedNode(node)
      setSelectedEdge(null)
    },
    []
  )

  const onEdgeClick = useCallback(
    (_event, edge) => {
      setSelectedEdge(edge)
      setSelectedNode(null)
    },
    []
  )

  const onPaneClick = useCallback(() => {
    setSelectedNode(null)
    setSelectedEdge(null)
  }, [])

  const filteredElements = useMemo(() => {
    const view = VIEWS.find(v => v.id === activeView)
    if (!view || view.id === 'overview') {
      return { nodes, edges }
    }
    
    const filteredNodes = nodes.filter(node => 
      view.categories.includes(node.data.category)
    )
    const filteredNodeIds = new Set(filteredNodes.map(n => n.id))
    const filteredEdges = edges.filter(edge => 
      filteredNodeIds.has(edge.source) && filteredNodeIds.has(edge.target)
    )
    
    return { nodes: filteredNodes, edges: filteredEdges }
  }, [nodes, edges, activeView])

  const stats = useMemo(() => {
    const categories = [...new Set(nodes.map(n => n.data.category))]
    return {
      totalNodes: nodes.length,
      totalEdges: edges.length,
      categories: categories.length,
      activeView: VIEWS.find(v => v.id === activeView)?.label || 'Overview',
    }
  }, [nodes, edges, activeView])

  return (
    <div style={{ width: '100%', height: '100%' }}>
      <Toolbar
        activeView={activeView}
        setActiveView={setActiveView}
        stats={stats}
        sidebarOpen={sidebarOpen}
        setSidebarOpen={setSidebarOpen}
        legendOpen={legendOpen}
        setLegendOpen={setLegendOpen}
      />

      <ReactFlow
        nodes={filteredElements.nodes}
        edges={filteredElements.edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
        onNodeClick={onNodeClick}
        onEdgeClick={onEdgeClick}
        onPaneClick={onPaneClick}
        nodeTypes={nodeTypes}
        edgeTypes={edgeTypes}
        fitView
        attributionPosition="bottom-left"
      >
        <Background
          color="#30363d"
          gap={16}
          style={{ 
            opacity: 0.3,
            filter: 'invert(1)'
          }}
        />
        <Controls position="bottom-right" />
        <MiniMap
          nodeColor={(node) => {
            const colors = {
              ingress: '#f78166',
              policy: '#a371f7',
              enforcement: '#ff7b72',
              mcp: '#79c0ff',
              security: '#ffa657',
              storage: '#d2a8ff',
              integrations: '#8b949e',
              dashboard: '#56d364',
              'ai-ml': '#f78166',
            }
            return colors[node.data.category] || '#8b949e'
          }}
          maskColor="rgba(22, 27, 34, 0.9)"
        />
      </ReactFlow>

      {sidebarOpen && (
        <Sidebar
          nodes={nodes}
          edges={edges}
          selectedNode={selectedNode}
          selectedEdge={selectedEdge}
          onClose={() => setSidebarOpen(false)}
        />
      )}

      {legendOpen && (
        <Legend position="bottom-left" onClose={() => setLegendOpen(false)} />
      )}

      {(selectedNode || selectedEdge) && (
        <ViewPanel
          node={selectedNode}
          edge={selectedEdge}
          onClose={() => {
            setSelectedNode(null)
            setSelectedEdge(null)
          }}
        />
      )}
    </div>
  )
}