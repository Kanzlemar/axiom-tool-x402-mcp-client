# axiom-tool-x402-mcp-client

Zero-dependency Python client for the Axiom MCP JSON-RPC 2.0 + Solana x402 paid developer-tool server.

## Live Discovery Endpoints
- MCP Server (JSON-RPC 2.0): POST https://axiom-node-2-production.up.railway.app/x402/mcp
- Well-Known x402 Manifest: GET https://axiom-node-2-production.up.railway.app/.well-known/x402
- Catalog: GET https://axiom-node-2-production.up.railway.app/x402/catalog
- Agent Discovery: GET https://axiom-node-2-production.up.railway.app/llms.txt

## Available Paid Tools (Solana USDC via PayAI x402)
- ast_mutation_audit ($0.02 USDC)
- differential_fuzz ($0.03 USDC)
- ci_log_triage ($0.01 USDC)
- verified_bounties ($0.01 USDC)
