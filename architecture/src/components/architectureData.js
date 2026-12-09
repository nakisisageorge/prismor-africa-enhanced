export const VIEWS = [
  { id: 'overview', label: 'Overview', icon: '[OVW]', categories: [] },
  { id: 'ingress', label: 'Ingress & Hooks', icon: '[WEB]', categories: ['ingress'] },
  { id: 'policy', label: 'Policy Engine', icon: '[POL]', categories: ['policy', 'enforcement'] },
  { id: 'mcp', label: 'MCP Gateway', icon: '[MCP]', categories: ['mcp', 'integrations'] },
  { id: 'security', label: 'Security Layer', icon: '[SEC]', categories: ['security', 'ai-ml'] },
  { id: 'storage', label: 'Storage & Audit', icon: '[DB]', categories: ['storage', 'audit'] },
  { id: 'dashboard', label: 'Dashboard & Ops', icon: '[DSH]', categories: ['dashboard'] },
]

export const NODE_CATEGORIES = [
  { id: 'ingress', label: 'Ingress', color: '#f78166', icon: '[WEB]' },
  { id: 'policy', label: 'Policy', color: '#a371f7', icon: '[POL]' },
  { id: 'enforcement', label: 'Enforcement', color: '#ff7b72', icon: '[SHD]' },
  { id: 'mcp', label: 'MCP Gateway', color: '#79c0ff', icon: '[MCP]' },
  { id: 'security', label: 'Security', color: '#ffa657', icon: '[SEC]' },
  { id: 'storage', label: 'Storage', color: '#d2a8ff', icon: '[DB]' },
  { id: 'integrations', label: 'Integrations', color: '#8b949e', icon: '[INT]' },
  { id: 'dashboard', label: 'Dashboard', color: '#56d364', icon: '[DSH]' },
  { id: 'ai-ml', label: 'AI/ML', color: '#f78166', icon: '[AI]' },
]

export const initialNodes = [
  // Ingress Layer
  {
    id: 'claude-code',
    type: 'prismorNode',
    position: { x: 100, y: 100 },
    data: {
      label: 'Claude Code',
      description: 'IDE Hook Integration',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '10k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },
  {
    id: 'codex-cli',
    type: 'prismorNode',
    position: { x: 100, y: 220 },
    data: {
      label: 'Codex CLI',
      description: 'OpenAI Codex Hook',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '8k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },
  {
    id: 'gemini-cli',
    type: 'prismorNode',
    position: { x: 100, y: 340 },
    data: {
      label: 'Gemini CLI',
      description: 'Google Gemini Hook',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '5k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },
  {
    id: 'cursor',
    type: 'prismorNode',
    position: { x: 100, y: 460 },
    data: {
      label: 'Cursor',
      description: 'Cursor Editor Hook',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '6k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },
  {
    id: 'copilot',
    type: 'prismorNode',
    position: { x: 100, y: 580 },
    data: {
      label: 'GitHub Copilot',
      description: 'Copilot Chat Hook',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '4k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },
  {
    id: 'opencode',
    type: 'prismorNode',
    position: { x: 100, y: 700 },
    data: {
      label: 'OpenCode',
      description: 'OpenCode Hook',
      category: 'ingress',
      metrics: { latency: '<1ms', throughput: '3k/s' },
      tags: ['hook', 'stdio', 'real-time'],
    },
  },

  // Proxy / LLM Lane
  {
    id: 'llm-proxy',
    type: 'prismorNode',
    position: { x: 400, y: 400 },
    data: {
      label: 'LLM Proxy',
      description: 'Model Traffic Governance',
      category: 'ingress',
      metrics: { latency: '2ms', throughput: '50k/s' },
      tags: ['proxy', 'anthropic', 'openai', 'google'],
    },
  },

  // Policy Engine Layer
  {
    id: 'policy-engine',
    type: 'prismorNode',
    position: { x: 700, y: 200 },
    data: {
      label: 'Policy Engine',
      description: 'Rule Evaluation & Decisions',
      category: 'policy',
      metrics: { latency: '0.5ms', throughput: '100k/s' },
      tags: ['rules', 'observe', 'enforce', 'yaml'],
    },
  },
  {
    id: 'semantic-guard',
    type: 'prismorNode',
    position: { x: 700, y: 350 },
    data: {
      label: 'Semantic Guard',
      description: 'LLM Judge + Heuristic PI Detection',
      category: 'ai-ml',
      metrics: { latency: '50ms', throughput: '1k/s' },
      tags: ['prompt-injection', 'llm-judge', 'heuristic'],
    },
  },
  {
    id: 'secret-cloaking',
    type: 'prismorNode',
    position: { x: 700, y: 500 },
    data: {
      label: 'Secret Cloaking',
      description: 'Credential Masking & Vault',
      category: 'security',
      metrics: { latency: '1ms', throughput: '50k/s' },
      tags: ['vault', 'masking', 'env', 'files'],
    },
  },
  {
    id: 'sandbox',
    type: 'prismorNode',
    position: { x: 700, y: 650 },
    data: {
      label: 'OS Sandbox',
      description: 'Seatbelt / Landlock / bubblewrap',
      category: 'enforcement',
      metrics: { latency: '10ms', throughput: '5k/s' },
      tags: ['seatbelt', 'landlock', 'bubblewrap'],
    },
  },

  // Enforcement Layer
  {
    id: 'hook-dispatch',
    type: 'prismorNode',
    position: { x: 1000, y: 150 },
    data: {
      label: 'Hook Dispatch',
      description: 'Tool Call Interception',
      category: 'enforcement',
      metrics: { latency: '0.2ms', throughput: '200k/s' },
      tags: ['dispatch', 'sync', 'async', 'fail-closed'],
    },
  },
  {
    id: 'approvals',
    type: 'prismorNode',
    position: { x: 1000, y: 300 },
    data: {
      label: 'Approvals / HITL',
      description: 'Human-in-the-Loop Decisions',
      category: 'enforcement',
      metrics: { latency: 'varies', throughput: '100/s' },
      tags: ['human', 'step-up', 'pause', 'dashboard'],
    },
  },
  {
    id: 'egress-control',
    type: 'prismorNode',
    position: { x: 1000, y: 450 },
    data: {
      label: 'Egress Control',
      description: 'Network Allowlist Enforcement',
      category: 'enforcement',
      metrics: { latency: '1ms', throughput: '10k/s' },
      tags: ['allowlist', 'dns', 'tls', 'proxy'],
    },
  },
  {
    id: 'rate-limits',
    type: 'prismorNode',
    position: { x: 1000, y: 600 },
    data: {
      label: 'Rate Limits',
      description: 'Per-Identity Quotas',
      category: 'enforcement',
      metrics: { latency: '0.1ms', throughput: '1M/s' },
      tags: ['quotas', 'rolling', 'identity'],
    },
  },

  // MCP Gateway
  {
    id: 'mcp-gateway',
    type: 'prismorNode',
    position: { x: 1300, y: 200 },
    data: {
      label: 'MCP Gateway',
      description: 'Tool Filtering & Access Control',
      category: 'mcp',
      metrics: { latency: '2ms', throughput: '20k/s' },
      tags: ['stdio', 'http', 'sse', 'oauth', 'filter'],
    },
  },
  {
    id: 'mcp-allowlist',
    type: 'prismorNode',
    position: { x: 1300, y: 350 },
    data: {
      label: 'MCP Allowlist',
      description: 'Approved Servers & Tools',
      category: 'mcp',
      metrics: { latency: '0.5ms', throughput: '50k/s' },
      tags: ['allowlist', 'pins', 'capabilities'],
    },
  },

  // Security Layer
  {
    id: 'supply-chain',
    type: 'prismorNode',
    position: { x: 1300, y: 500 },
    data: {
      label: 'Supply Chain',
      description: 'Dep Scan & Advisory Feed',
      category: 'security',
      metrics: { latency: '100ms', throughput: '100/s' },
      tags: ['cve', 'osv', 'advisory', 'lockfile'],
    },
  },
  {
    id: 'canary',
    type: 'prismorNode',
    position: { x: 1300, y: 650 },
    data: {
      label: 'Canary Probes',
      description: 'RCE Detection Probes',
      category: 'security',
      metrics: { latency: '50ms', throughput: '10/s' },
      tags: ['rce', 'probe', 'detection'],
    },
  },

  // Storage & Audit
  {
    id: 'session-store',
    type: 'prismorNode',
    position: { x: 1600, y: 150 },
    data: {
      label: 'Session Store',
      description: 'SQLite + WAL Event Log',
      category: 'storage',
      metrics: { latency: '1ms', throughput: '10k/s' },
      tags: ['sqlite', 'wal', 'events', 'sessions'],
    },
  },
  {
    id: 'audit-trail',
    type: 'prismorNode',
    position: { x: 1600, y: 300 },
    data: {
      label: 'Audit Trail',
      description: 'Signed Tamper-Evident Logs',
      category: 'storage',
      metrics: { latency: '2ms', throughput: '5k/s' },
      tags: ['hmac', 'ed25519', 'receipts', 'compliance'],
    },
  },
  {
    id: 'metrics',
    type: 'prismorNode',
    position: { x: 1600, y: 450 },
    data: {
      label: 'Metrics / Telemetry',
      description: 'Prometheus / OTEL / Sinks',
      category: 'storage',
      metrics: { latency: '5ms', throughput: '1k/s' },
      tags: ['prometheus', 'otel', 'sinks', 'grafana'],
    },
  },

  // Integrations / Framework Adapters
  {
    id: 'framework-adapters',
    type: 'prismorNode',
    position: { x: 1900, y: 200 },
    data: {
      label: 'Framework Adapters',
      description: '15+ Agent Frameworks',
      category: 'integrations',
      metrics: { latency: '1ms', throughput: '10k/s' },
      tags: ['langchain', 'crewai', 'autogen', 'openai-agents'],
    },
  },
  {
    id: 'cloud-agents',
    type: 'prismorNode',
    position: { x: 1900, y: 350 },
    data: {
      label: 'Cloud Agent Coverage',
      description: 'Proxy for Unhookable Agents',
      category: 'integrations',
      metrics: { latency: '5ms', throughput: '5k/s' },
      tags: ['bedrock', 'vertex', 'azure', 'copilot-studio'],
    },
  },

  // Dashboard & Operations
  {
    id: 'web-dashboard',
    type: 'prismorNode',
    position: { x: 2200, y: 200 },
    data: {
      label: 'Web Dashboard',
      description: 'React Flow Visualization',
      category: 'dashboard',
      metrics: { latency: '10ms', throughput: '100/s' },
      tags: ['react', 'realtime', 'sessions', 'approvals'],
    },
  },
  {
    id: 'cli-traces',
    type: 'prismorNode',
    position: { x: 2200, y: 350 },
    data: {
      label: 'CLI Traces',
      description: 'Terminal Session Browser',
      category: 'dashboard',
      metrics: { latency: '5ms', throughput: '500/s' },
      tags: ['tui', 'terminal', 'filter', 'search'],
    },
  },
  {
    id: 'iam',
    type: 'prismorNode',
    position: { x: 2200, y: 500 },
    data: {
      label: 'IAM / Identity',
      description: 'Agent Identity & Permissions',
      category: 'dashboard',
      metrics: { latency: '1ms', throughput: '10k/s' },
      tags: ['identity', 'rbac', 'attribution', 'subagents'],
    },
  },
]

export const initialEdges = [
  // Ingress to Proxy/Policy
  { id: 'e1', source: 'claude-code', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e2', source: 'codex-cli', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e3', source: 'gemini-cli', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e4', source: 'cursor', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e5', source: 'copilot', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e6', source: 'opencode', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },
  { id: 'e7', source: 'llm-proxy', target: 'hook-dispatch', type: 'prismorEdge', data: { type: 'tool-call' } },

  // Hook Dispatch to Policy Engine
  { id: 'e8', source: 'hook-dispatch', target: 'policy-engine', type: 'prismorEdge', data: { type: 'policy-eval' } },
  { id: 'e9', source: 'hook-dispatch', target: 'semantic-guard', type: 'prismorEdge', data: { type: 'security-check' } },
  { id: 'e10', source: 'hook-dispatch', target: 'secret-cloaking', type: 'prismorEdge', data: { type: 'security-check' } },
  { id: 'e11', source: 'hook-dispatch', target: 'sandbox', type: 'prismorEdge', data: { type: 'tool-call' } },

  // Policy Engine to Enforcement
  { id: 'e12', source: 'policy-engine', target: 'approvals', type: 'prismorEdge', data: { type: 'policy-eval' } },
  { id: 'e13', source: 'policy-engine', target: 'egress-control', type: 'prismorEdge', data: { type: 'policy-eval' } },
  { id: 'e14', source: 'policy-engine', target: 'rate-limits', type: 'prismorEdge', data: { type: 'policy-eval' } },

  // Policy to MCP Gateway
  { id: 'e15', source: 'policy-engine', target: 'mcp-gateway', type: 'prismorEdge', data: { type: 'mcp' } },
  { id: 'e16', source: 'policy-engine', target: 'mcp-allowlist', type: 'prismorEdge', data: { type: 'mcp' } },

  // Security Layer
  { id: 'e17', source: 'policy-engine', target: 'supply-chain', type: 'prismorEdge', data: { type: 'security-check' } },
  { id: 'e18', source: 'policy-engine', target: 'canary', type: 'prismorEdge', data: { type: 'security-check' } },

  // Storage
  { id: 'e19', source: 'hook-dispatch', target: 'session-store', type: 'prismorEdge', data: { type: 'data-flow' } },
  { id: 'e20', source: 'policy-engine', target: 'audit-trail', type: 'prismorEdge', data: { type: 'audit' } },
  { id: 'e21', source: 'approvals', target: 'audit-trail', type: 'prismorEdge', data: { type: 'audit' } },
  { id: 'e22', source: 'semantic-guard', target: 'audit-trail', type: 'prismorEdge', data: { type: 'audit' } },
  { id: 'e23', source: 'audit-trail', target: 'metrics', type: 'prismorEdge', data: { type: 'data-flow' } },

  // Integrations
  { id: 'e24', source: 'mcp-gateway', target: 'framework-adapters', type: 'prismorEdge', data: { type: 'mcp' } },
  { id: 'e25', source: 'mcp-allowlist', target: 'framework-adapters', type: 'prismorEdge', data: { type: 'config' } },
  { id: 'e26', source: 'policy-engine', target: 'cloud-agents', type: 'prismorEdge', data: { type: 'data-flow' } },

  // Dashboard
  { id: 'e27', source: 'session-store', target: 'web-dashboard', type: 'prismorEdge', data: { type: 'data-flow' } },
  { id: 'e28', source: 'audit-trail', target: 'web-dashboard', type: 'prismorEdge', data: { type: 'data-flow' } },
  { id: 'e29', source: 'approvals', target: 'web-dashboard', type: 'prismorEdge', data: { type: 'data-flow' } },
  { id: 'e30', source: 'session-store', target: 'cli-traces', type: 'prismorEdge', data: { type: 'data-flow' } },
  { id: 'e31', source: 'iam', target: 'policy-engine', type: 'prismorEdge', data: { type: 'config' } },
  { id: 'e32', source: 'iam', target: 'web-dashboard', type: 'prismorEdge', data: { type: 'data-flow' } },
]