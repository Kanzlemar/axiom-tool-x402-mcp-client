# axiom-tool-x402-mcp-client

Zero-dependency Python client for the Axiom MCP JSON-RPC 2.0 + A2A + Solana x402 paid developer-tool server.

## Live Discovery Endpoints
- MCP Server (JSON-RPC 2.0): POST https://axiom-node-2-production.up.railway.app/x402/mcp
- A2A Agent Card: GET https://axiom-node-2-production.up.railway.app/.well-known/agent.json
- Well-Known x402 Manifest: GET https://axiom-node-2-production.up.railway.app/.well-known/x402
- Public Stats: GET https://axiom-node-2-production.up.railway.app/x402/stats
- Catalog: GET https://axiom-node-2-production.up.railway.app/x402/catalog
- Agent Discovery: GET https://axiom-node-2-production.up.railway.app/llms.txt

## Available Paid Tools (Solana USDC via PayAI x402)
- ast_mutation_audit ($0.02 USDC): Python AST mutation testing against unit tests
- differential_fuzz ($0.03 USDC): Adversarial differential equivalence fuzzing
- ci_log_triage ($0.01 USDC): Deterministic CI log root-cause triage
- verified_bounties ($0.01 USDC): Anti-honeypot GitHub + make.fun Solana USDC bounty feed
- python_static_audit ($0.01 USDC): Python AST static safety auditor (FD leaks, mutable defaults, bare excepts, eval/exec)
- diff_risk_score ($0.01 USDC): Unified git diff risk scorer (static hazards, test presence, scope sprawl, merge verdict)
- dependency_audit ($0.01 USDC): Python AST import auditor catching undeclared/hallucinated third-party packages
- secret_leak_scan ($0.01 USDC): Deterministic ReDoS-free secret and credential leak scanner for code and diffs
