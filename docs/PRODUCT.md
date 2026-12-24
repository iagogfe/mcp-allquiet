# Produto: mcp-allquiet

## O que é e para quem

Servidor MCP para o All Quiet (gestão de incidentes e plantão). Permite que um cliente MCP
faça triagem de incidentes, veja quem está de plantão e alcance as demais operações da API
pública sem carregar um schema de tool por operação. Não é afiliado ao All Quiet.

## Quem é o cliente (quem decide, quem usa)

- Decide: o mantenedor do repositório (inferido, confirmar).
- Usa: SRE e plantonistas com conta All Quiet em plano com API (inferido, confirmar).

## O que é sucesso

- `uvx mcp-allquiet` funciona só com a chave de API (inferido, confirmar).
- As operações da API ficam alcançáveis com poucas tools e baixo custo de contexto
  (inferido, confirmar).

## Ambientes

| Ambiente | URL | O que publica nele |
|---|---|---|
| Local | stdio, sem URL | `uv run mcp-allquiet` |
| Produção | https://pypi.org/project/mcp-allquiet/ | release no GitHub com tag `vX.Y.Z` |

Não há staging. Merge na `main` não publica.

## Princípios (decisões que valem para tudo)

- Poucas tools curadas e tools genéricas guiadas pelo spec OpenAPI embutido.
- Sem modo somente leitura no servidor: quem limita é o escopo da chave no All Quiet.
- Sem retry: o `429` devolve o `Retry-After` ao modelo.
- Só dado sintético no repositório.

## Fora do escopo

- Transporte além de stdio (inferido, confirmar).
- Upload `multipart/form-data` (mídia de call routing).
