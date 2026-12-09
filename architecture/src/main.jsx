import React from 'react'
import { createRoot } from 'react-dom/client'
import ArchitectureView from './components/ArchitectureView'
import './styles.css'

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <ArchitectureView />
  </React.StrictMode>
)