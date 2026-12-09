# DESIGN_DOCUMENT.md

# Prismor Africa Enhanced - Design Document

## 1. Original Architecture

### 1.1 Prismor Core Architecture

Prismor is a self-hosted runtime control plane for AI coding agents, providing:

- **Policy Engine**: Centralized rule evaluation for tool calls with observe/enforce modes
- **Hook Dispatch**: Real-time interception of AI agent tool calls across 15+ frameworks
- **MCP Gateway**: Multi-transport (stdio, HTTP, SSE) Model Context Protocol gateway
- **Secret Cloaking**: Credential masking with vault-based storage
- **OS Sandbox**: Seatbelt (macOS), Landlock (Linux), AppContainer (Windows) isolation
- **Egress Control**: Network allowlist enforcement
- **Audit Trail**: Tamper-evident signed logs with HMAC/Ed25519
- **Dashboard**: Local web UI for session monitoring and approvals
- **Framework Adapters**: 15+ AI agent framework integrations (LangChain, CrewAI, AutoGen, etc.)

### 1.2 Original Technology Stack

- **Language**: Python 3.8+
- **Package Manager**: Hatch
- **Testing**: pytest with xdist, 200+ test files
- **CI/CD**: GitHub Actions (tests, security-regression, static-analysis, release)
- **Distribution**: PyPI, Docker
- **Architecture**: Modular runtime with plugin system

### 1.3 Original Capabilities

| Capability | Description |
|------------|-------------|
| Policy Engine | YAML-based rules with per-rule observe/enforce modes |
| Prompt Injection Defense | Hybrid heuristic + LLM judge semantic guard |
| Secret Management | Cloaking with vault, env/file scanning |
| Supply Chain | Dependency scanning, advisory feed, lockfile integrity |
| MCP Gateway | stdio, HTTP, SSE transports with tool filtering |
| Sandbox | Cross-platform OS-level isolation |
| Audit | Signed receipts, OWASP/NIST AI RMF/EU AI Act mapping |
| Identity | Per-agent IAM with subagent inheritance |

---

## 2. Problems Identified

### 2.1 Missing Portfolio-Standard Features

1. **No Benchmark Regression Detection**: No automated performance tracking or regression alerts
2. **No Interactive Architecture Visualization**: Static docs only, no React Flow exploration
3. **No Comprehensive Documentation Suite**: Missing DESIGN_DOCUMENT, PORTFOLIO_CASE_STUDY, BEFORE_AFTER
4. **Basic CI/CD Security**: No TruffleHog, Semgrep, CycloneDX SBOM, OSV scanning
5. **No African Market Specialization**: Generic threat patterns, no African fintech context

### 2.2 African Market Gaps

1. **Mobile Money Fraud**: 18+ providers (M-Pesa, MTN MoMo, Airtel, Orange, Wave, EcoCash, Paga, OPay, Flutterwave, Chipper Cash, WorldRemit, Paystack, Vodacom, Tigo Pesa, Halopesa, Eazzy Pay, M-Pawa, MoKash) with no specific detection
2. **Regulatory Compliance**: 50+ authorities (KRA, URA, FIRS, GRA, SARS, BoU, CBK, BNR, CBN, etc.) with no policy packs
3. **PII Patterns**: 23 African currencies, 13 locales, 7 languages with no specialized detection
4. **MCP Tools**: No African fintech MCP tools for currency conversion, compliance checking, payment rail monitoring

### 2.3 Documentation Gaps

- No architecture decision records
- No before/after engineering comparison
- No portfolio case study for showcase
- No interactive documentation tree

---

## 3. Proposed Architecture

### 3.1 Enhanced Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        PRISMOR AFRICA ENHANCED                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │   Ingress    │  │   Policy     │  │ Enforcement  │  │   Storage    │   │
│  │   Layer      │──▶│   Engine     │──▶│   Layer      │──▶│   Layer      │   │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘   │
│        │                  │                  │                  │          │
│        ▼                  ▼                  ▼                  ▼          │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    AFRICA ENHANCEMENT LAYER                          │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐    │  │
│  │  │   Threat    │ │     PII     │ │ Compliance  │ │   MCP       │    │  │
│  │  │ Intelligence│ │ Detection   │ │ Policy Packs│ │ Tools       │    │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘    │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    OBSERVABILITY LAYER                               │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐    │  │
│  │  │ Benchmark   │ │ Architecture│ │  Dashboard  │ │  Audit      │    │  │
│  │  │ Regression  │ │ Visualization│ │ Enhancement │ │ Trail       │    │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘    │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 New Components

#### 3.2.1 Benchmark Regression Detection System (`prismor/runtime/benchmark/`)

- **Storage**: SQLite-based persistence (`~/.prismor/benchmarks.db`)
- **Categories**: policy_engine, mcp_gateway, semantic_guard, secret_cloaking, sandbox, hooks, dashboard, supply_chain, audit, cli_performance
- **Runner**: Configurable iterations, warmup, median aggregation
- **Detector**: 5% threshold, trend analysis, alert persistence
- **CLI**: `prismor benchmark run|baseline|regressions|report|trend`

#### 3.2.2 African Threat Intelligence (`prismor/runtime/africa/threats.py`)

- **23 Mobile Money Fraud Patterns**: M-Pesa, MTN MoMo, Airtel, Orange, Wave, EcoCash, Paga, OPay, Flutterwave, Chipper Cash, WorldRemit, Paystack, Vodacom, Tigo Pesa, Halopesa, Eazzy Pay, M-Pawa, MoKash
- **2 Fintech Supply Chain Patterns**: Fake SDK detection, malicious package detection
- **8 Regulatory PII Patterns**: KRA PIN, Nigerian BVN, Ghana Card, SA ID, NIDA, NRC, Uganda NIN
- **Severity Levels**: low, medium, high, critical with weighted scoring
- **Default Policy Rules**: 3 pre-configured rule sets for enforce mode

#### 3.2.3 African PII Detection (`prismor/runtime/africa/pii.py`)

- **43 National ID Patterns**: Kenya, Nigeria, Ghana, South Africa, Tanzania, Uganda, Rwanda, Ethiopia, Egypt, Morocco, Senegal, Ivory Coast, Zambia, Zimbabwe
- **18 Financial Identifier Patterns**: Mobile money numbers, bank accounts, SWIFT/BIC, IBAN
- **13 Contact Patterns**: Phone numbers by country, email with African ccTLDs
- **4 Location Patterns**: Postal codes for SA, Kenya, Nigeria, Ghana
- **Language Mapping**: 11 languages (en, sw, am, ha, yo, zu, xh, af, ar, fr, pt, rw) across 30+ countries

#### 3.2.4 African Compliance Policy Packs (`prismor/runtime/africa/compliance.py`)

- **7 Country Packs**: Kenya, Nigeria, Ghana, South Africa, Rwanda, Uganda, Tanzania
- **4 Regional Packs**: EAC, ECOWAS, SADC, African Union
- **11 Regulations Covered**: Data Protection Acts, CBK/CBN/BoG/BoU/BNR/BoT/CBN guidelines, POPIA, FICA, NDPR, AU Malabo Convention
- **40+ Pre-configured Rules**: Ready for enforce mode deployment

#### 3.2.5 African MCP Tools (`prismor/runtime/africa/mcp_tools.py`)

- **9 Tool Categories**: mobile_money, currency, compliance, payment_rail, merchant, bank, fees, calendar, sanctions
- **35+ Tools**: Lookup, validation, conversion, compliance checking, fee calculation, sanctions screening
- **18 Countries Supported**: KE, NG, GH, ZA, UG, TZ, RW, ET, EG, MA, SN, CI, CM, ZW, ZM, MW, BW, NA

#### 3.2.6 Interactive Architecture Visualization (`architecture/`)

- **React Flow Based**: Node/edge graph with 30+ nodes, 30+ edges
- **7 Views**: Overview, Ingress, Policy, MCP, Security, Storage, Dashboard
- **Features**: Pan/zoom, minimap, sidebar explorer, detail panels, legend
- **Responsive**: Desktop and mobile support
- **Deployable**: Static build to GitHub Pages

#### 3.2.7 Documentation Suite

- **DESIGN_DOCUMENT.md**: This document
- **PORTFOLIO_CASE_STUDY.md**: Professional case study
- **BEFORE_AFTER.md**: Engineering comparison table
- **Interactive Docs Tree**: Navigable architecture documentation

---

## 4. New Architecture Details

### 4.1 Data Flow with African Enhancements

```
User/Agent Tool Call
        │
        ▼
┌───────────────────┐
│ Hook Dispatch     │  ◄── 15+ framework hooks
│ (Interception)    │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ African Threat    │  ◄── Mobile money fraud, fintech supply chain,
│ Intelligence      │      regulatory PII patterns
│ (Pre-filter)      │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Secret Cloaking   │  ◄── African financial identifier masking
│ (Enhanced)        │      (KRA PIN, BVN, Ghana Card, etc.)
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Policy Engine     │  ◄── African compliance policy packs
│ (Enhanced)        │      (Kenya, Nigeria, Ghana, SA, Regional)
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Enforcement Layer │  ◄── Sandbox, Egress, Rate limits, Approvals
│ (Enhanced)        │      with African context
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Storage & Audit   │  ◄── Benchmark data, regression alerts,
│ (Enhanced)        │      African threat audit trail
└───────────────────┘
```

### 4.2 Benchmark Regression Detection Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Run        │────▶│  Store      │────▶│  Compare    │────▶│  Alert/     │
│  Benchmarks │     │  Results    │     │  Baselines  │     │  Trend      │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
       │                   │                   │                   │
       ▼                   ▼                   ▼                   ▼
  10 categories      SQLite DB          5% threshold         Alerts +
  50+ benchmarks     persistent         regression           trend data
  configurable                                            analysis
  iterations
```

### 4.3 African MCP Tool Integration

```
MCP Client (Claude, Codex, etc.)
        │
        ▼
┌───────────────────┐
│ MCP Gateway       │  ◄── stdio, HTTP, SSE transports
│ (Enhanced)        │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ African MCP Tools │  ◄── 35+ tools across 9 categories
│ Registry          │
└─────────┬─────────┘
          │
    ┌─────┴─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐
    ▼           ▼     ▼     ▼     ▼     ▼     ▼     ▼     ▼
 Mobile$  Currency  Compliance Payment  Merchant Bank  Fees  Calendar Sanctions
 Money     Conversion  Check    Rail      Lookup  Lookup Calc   Holidays Screen
```

---

## 5. Technology Decisions

### 5.1 Benchmark System: SQLite + Python

**Decision**: Use SQLite for benchmark persistence instead of external databases.

**Rationale**:
- Zero-configuration, file-based, portable
- Built into Python standard library
- Sufficient for single-user/team benchmark tracking
- ACID compliant for data integrity
- Matches Prismor's existing SQLite usage for session storage

**Alternatives Considered**:
- PostgreSQL: Overkill for local benchmarking
- InfluxDB: Time-series optimized but adds dependency
- JSON files: No concurrent access safety, no querying

### 5.2 Architecture Visualization: React Flow

**Decision**: Use React Flow for interactive architecture diagrams.

**Rationale**:
- Purpose-built for node/edge graphs
- Built-in pan/zoom, minimap, selection
- TypeScript support, React ecosystem
- MIT license, active maintenance
- Used in production by Stripe, GitHub, Vercel

**Alternatives Considered**:
- D3.js: More flexible but steeper learning curve
- Mermaid: Static only, no interactivity
- Cytoscape: More complex API
- Custom Canvas: High maintenance burden

### 5.3 African Pattern Matching: Regex + Python

**Decision**: Compile regex patterns at module load, use Python's `re` module.

**Rationale**:
- Zero external dependencies
- Fast enough for hook-layer latency requirements
- Patterns are deterministic and auditable
- Easy to test and validate
- Matches Prismor's existing pattern approach

**Alternatives Considered**:
- Aho-Corasick: Faster for many patterns but adds complexity
- Rust extensions: Better performance but build complexity
- ML-based: Non-deterministic, hard to audit

### 5.4 Policy Packs: YAML + Dataclasses

**Decision**: Define policy packs as Python dataclasses, serializable to YAML.

**Rationale**:
- Type-safe with IDE support
- Easy to version control and diff
- Direct integration with Prismor's YAML policy engine
- Dataclasses provide validation and defaults

### 5.5 Documentation: Static Site (Vite + React)

**Decision**: Build architecture visualization as static React app deployed to GitHub Pages.

**Rationale**:
- No server infrastructure needed
- Free hosting on GitHub Pages
- Fast CDN delivery globally
- Version-controlled with code
- Matches existing Prismor documentation approach

---

## 6. Security Decisions

### 6.1 Threat Pattern Security

- **No Pattern Storage in Logs**: Patterns matched but not logged in detail
- **Severity-Based Enforcement**: Critical patterns enforce, others observe by default
- **False Positive Mitigation**: Context-aware patterns (require provider + action keywords)
- **Regular Updates**: Advisory feed mechanism for new threat patterns

### 6.2 PII Detection Security

- **No PII in Benchmarks**: Benchmark data uses synthetic values only
- **Pattern Compilation**: Patterns compiled at startup, not runtime
- **Language Isolation**: African language patterns don't interfere with global patterns
- **Audit Trail**: All PII detections logged with hash, not raw values

### 6.3 MCP Tool Security

- **Permission Scopes**: Each tool declares required permissions
- **Rate Limiting**: Per-tool rate limits prevent abuse
- **Input Validation**: JSON Schema validation on all parameters
- **No Credentials in Tools**: Tools use external APIs with user-provided credentials

### 6.4 Benchmark Data Security

- **Local Only**: SQLite database stays on user machine
- **No Telemetry**: Benchmark results not sent anywhere by default
- **Git Ignore**: `.prismor/benchmarks.db` in `.gitignore`
- **Export Control**: JSON export for CI/CD integration only on demand

---

## 7. Performance Decisions

### 7.1 Benchmark Overhead

- **Target**: <1ms per benchmark iteration
- **Warmup**: 2 iterations excluded from results
- **Median Aggregation**: Resistant to outliers
- **Parallel Execution**: pytest-xdist for category parallelism

### 7.2 Pattern Matching Performance

- **Pre-compilation**: All regex compiled at module import
- **Category Filtering**: Only relevant patterns loaded per context
- **Short-circuit**: Critical patterns checked first
- **Target**: <0.5ms per hook call for pattern matching

### 7.3 Architecture Visualization Performance

- **Lazy Loading**: Views load on demand
- **Virtualization**: Only visible nodes rendered
- **Web Workers**: Layout computation off main thread
- **Target**: <100ms initial render, <16ms interactions

---

## 8. Scalability Considerations

### 8.1 Horizontal Scaling

- **Benchmark System**: Single-user, file-based (not distributed)
- **Policy Packs**: Additive, no conflicts between packs
- **MCP Tools**: Stateless, can run multiple instances
- **Visualization**: Static files, CDN-distributed

### 8.2 Data Growth

- **Benchmark DB**: ~1KB per run, ~1MB/year at daily runs
- **Audit Logs**: Existing rotation policies apply
- **Pattern Registry**: <100KB for all African patterns
- **Visualization Assets**: <5MB total build size

---

## 9. Deployment Architecture

### 9.1 Local Development

```
pip install -e .[dev]
prismor setup
prismor benchmark run --baseline
cd architecture && npm install && npm run dev
```

### 9.2 CI/CD Pipeline

```
.github/workflows/
├── tests.yml              # pytest with benchmark regression
├── security-regression.yml # TruffleHog, Semgrep, OSV
├── static-analysis.yml    # pyright, ruff, bandit
├── release.yml            # Build, test, publish to PyPI
└── architecture.yml       # Build React app, deploy to Pages
```

### 9.3 Production Deployment

- **PyPI**: `pip install prismor-africa-enhanced`
- **Docker**: `docker pull ghcr.io/nakisisageorge/prismor-africa-enhanced`
- **GitHub Pages**: `https://nakisisageorge.github.io/prismor-africa-enhanced/architecture/`

---

## 10. Testing Strategy

### 10.1 Unit Tests

- Pattern matching accuracy (positive/negative cases)
- Benchmark storage/retrieval
- Policy pack rule generation
- MCP tool schema validation
- PII detection precision/recall

### 10.2 Integration Tests

- End-to-end hook dispatch with African patterns
- MCP gateway with African tools
- Benchmark run → baseline → regression detection
- CI/CD pipeline with security scanning

### 10.3 Regression Tests

- Daily benchmark runs with 5% threshold
- Performance benchmarks for pattern matching
- Visualization rendering performance
- Security scan result comparison

### 10.4 Security Tests

- TruffleHog secret scanning
- Semgrep SAST rules
- OSV dependency vulnerability scanning
- CycloneDX SBOM generation
- License compliance checking

---

## 11. Future Improvements

### 11.1 Short Term (Next Sprint)

- [ ] Real-time threat feed integration
- [ ] African language NLP for semantic guard
- [ ] Mobile money transaction simulation for testing
- [ ] Webhook notifications for regression alerts

### 11.2 Medium Term (Next Quarter)

- [ ] Distributed benchmark aggregation
- [ ] ML-based anomaly detection for benchmarks
- [ ] African regulatory change monitoring
- [ ] Multi-tenant policy pack management

### 11.3 Long Term (Next Year)

- [ ] African fintech sandbox environment
- [ ] Real-time payment rail monitoring
- [ ] Cross-border transaction tracking
- [ ] Regulatory compliance automation

---

## 12. Appendix

### 12.1 File Structure

```
prismor-africa-enhanced/
├── prismor/
│   ├── runtime/
│   │   ├── benchmark/           # Benchmark regression detection
│   │   │   ├── __init__.py
│   │   │   ├── storage.py
│   │   │   ├── runner.py
│   │   │   ├── regression.py
│   │   │   └── cli.py
│   │   ├── africa/              # African enhancements
│   │   │   ├── __init__.py
│   │   │   ├── threats.py
│   │   │   ├── pii.py
│   │   │   ├── compliance.py
│   │   │   └── mcp_tools.py
│   │   └── cli.py               # Extended with benchmark commands
│   └── ...
├── architecture/                # React Flow visualization
│   ├── src/
│   │   ├── components/
│   │   │   ├── ArchitectureView.jsx
│   │   │   ├── PrismorNodes.jsx
│   │   │   ├── PrismorEdges.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Toolbar.jsx
│   │   │   ├── Legend.jsx
│   │   │   ├── ViewPanel.jsx
│   │   │   └── architectureData.js
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── docs/                        # Documentation
│   ├── DESIGN_DOCUMENT.md
│   ├── PORTFOLIO_CASE_STUDY.md
│   ├── BEFORE_AFTER.md
│   └── ...
├── tests/                       # Extended test suite
│   ├── test_benchmark_*.py
│   ├── test_africa_threats.py
│   ├── test_africa_pii.py
│   ├── test_africa_compliance.py
│   └── test_africa_mcp_tools.py
├── .github/workflows/           # Enhanced CI/CD
│   ├── tests.yml
│   ├── security-regression.yml
│   ├── static-analysis.yml
│   ├── release.yml
│   └── architecture.yml
├── pyproject.toml               # Updated with new dependencies
├── README.md                    # Enhanced with African features
├── DESIGN_DOCUMENT.md
├── PORTFOLIO_CASE_STUDY.md
├── BEFORE_AFTER.md
└── LICENSE
```

### 12.2 Configuration Examples

**Enable African Policy Packs:**
```yaml
# .prismor/policy.yaml
settings:
  default_mode: observe
rules:
  - id: african-mobile-money-fraud
    mode: enforce
  - id: african-pii-protection
    mode: enforce
  - id: kenya-compliance
    mode: enforce
```

**MCP Server with African Tools:**
```json
{
  "mcpServers": {
    "prismor-africa": {
      "command": "prismor",
      "args": ["mcp-gateway", "--tools", "africa-mobile-money,africa-currency,africa-compliance"]
    }
  }
}
```

**Benchmark Configuration:**
```bash
# Establish baselines
prismor benchmark run --baseline

# Daily regression check (CI/CD)
prismor benchmark run --threshold 5.0

# Generate report
prismor benchmark report --json > benchmark-report.json
```