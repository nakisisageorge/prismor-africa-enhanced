import React from 'react'
import { VIEWS } from './architectureData'

export const Toolbar = ({ 
  activeView, 
  setActiveView, 
  stats, 
  sidebarOpen, 
  setSidebarOpen,
  legendOpen,
  setLegendOpen,
}) => {
  return (
    <div className="toolbar">
      <div className="view-selector">
        {VIEWS.map(view => (
          <button
            key={view.id}
            className={`view-btn ${activeView === view.id ? 'active' : ''}`}
            onClick={() => setActiveView(view.id)}
            title={view.label}
          >
            {view.icon} {view.label}
          </button>
        ))}
      </div>
      
      <div className="toolbar-divider" />
      
      <button
        className={`toolbar-btn ${sidebarOpen ? 'active' : ''}`}
        onClick={() => setSidebarOpen(!sidebarOpen)}
      >
        [EXP] Explorer
      </button>
      
      <button
        className={`toolbar-btn ${legendOpen ? 'active' : ''}`}
        onClick={() => setLegendOpen(!legendOpen)}
      >
        [LEG] Legend
      </button>
      
      <div className="toolbar-divider" />
      
      <div style={{ display: 'flex', alignItems: 'center', gap: '16px', color: '#8b949e', fontSize: '12px' }}>
        <span>{stats.totalNodes} nodes</span>
        <span>•</span>
        <span>{stats.totalEdges} edges</span>
        <span>•</span>
        <span>{stats.categories} categories</span>
        <span>•</span>
        <span>{stats.activeView}</span>
      </div>
    </div>
  )
}