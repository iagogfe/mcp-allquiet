---
name: verify
description: Use antes de dizer que uma mudança neste repo está pronta, ao terminar uma feature ou bug, ou quando pedirem para testar, validar ou conferir o servidor MCP.
---

# Verify (mcp-allquiet)

1. `bash scripts/verify.sh`. Tem que terminar com PASS.
2. Fluxos para conferir à mão quando tocados (pelo MCP Inspector, ver README):
   - tools de incidente: só com uma organização de teste e ok do mantenedor;
   - `test_inbound_integration`: só contra integração muda, abre incidente real.
3. Depois de uma release: `uvx mcp-allquiet@<versão>` em ambiente limpo. O índice do PyPI
   pode levar alguns minutos para mostrar a versão nova.

Falhou → corrigir e rodar de novo. Não entregue com FAIL nem sem ter rodado.
