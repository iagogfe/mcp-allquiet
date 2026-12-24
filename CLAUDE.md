# mcp-allquiet

Cada linha deste arquivo existe porque um agente errou ou erraria isso. Errou de novo →
linha nova ou script. Linha que não previne erro → apagar. Conhecimento de feature vai
para `docs/`, lido quando a tarefa toca o assunto.

Servidor MCP (stdio) para a API pública do All Quiet, publicado no PyPI. Quem usa: quem
opera incidentes e plantão com um cliente MCP. Detalhe em `docs/PRODUCT.md`.
O repositório é público: nada de dado interno de quem mantém ou de quem usa.

## Comandos

```bash
uv sync --locked            # ambiente
uv run pytest               # testes (nunca tocam a rede)
uv run ruff check           # lint
uv run ruff format          # formatter
uv run ty check             # tipos
bash scripts/verify.sh      # tudo acima + wheel real respondendo por stdio
```

Não há app para subir nem compose: é uma biblioteca com CLI.

## Verificação obrigatória

- Antes de dizer pronto: `scripts/verify.sh` com PASS (skill `verify` em `.claude/skills/`).
- Depois de uma release, conferir a versão no PyPI antes de dizer "no ar".

## Onde estão as coisas

- Produto e decisões: `docs/PRODUCT.md`. Modelo de ameaça: `docs/SECURITY.md`.
  `SECURITY.md` na raiz é só a política de reporte de vulnerabilidade.
- Regras de contribuição e layout: `CONTRIBUTING.md`.
- Publicação: merge na `main` não publica. Release no GitHub com tag `vX.Y.Z` igual à
  `version` do `pyproject.toml` publica no PyPI (`.github/workflows/release.yml`).

## Gotchas que já causaram erro

- Fixture só sintética: nunca resposta real da API, chave, ID, nome ou e-mail de uma
  organização. Monte a partir dos schemas de `openapi.json`.
- `mcp` 2.x: tool que retorna `str` precisa de `structured_output=False`, e o contexto é
  `Context[httpx2.AsyncClient]`, senão o `ty` trata `lifespan_context` como `dict`.
- Status e severidade do incidente ficam em `events[]`, não no topo do recurso: vale o
  valor não nulo mais recente por `modification.timestamp`.
- A visão markdown do incidente não traz `allowedIntents`, por isso `get_incident` também
  lê o JSON.
- O spec declara lista na resposta do `PATCH /incident/{incidentId}`, mas a API devolve o
  incidente. O spec embutido não é prova do comportamento ao vivo.
- `PUT` substitui o objeto inteiro: `call_write` fica marcado como destrutivo.
- Personal access token não alcança time do qual o usuário não é membro: time criado pela
  API dá 403 até `POST /team-membership` como `Administrator`.
- Caminho com prefixo `/api/public/v1` (como na documentação) tem de ser aceito.
- O job semanal `pip-audit` quebra por CVE em dependência transitiva do `mcp`: corrige-se
  atualizando só o `uv.lock`.
- Actions de terceiros são pinadas por SHA completo. `zizmor` e `actionlint` rodam no CI.
- O POST de teste de integração abre incidente real e aciona o plantão se a integração
  não estiver muda. Nunca rode contra uma organização real sem ok.

## Regras de arquitetura

- A chave de API só vai para o host `https://` configurado. A URL de webhook vem da API,
  nunca do modelo, e é chamada por um client sem a chave.
- Tool genérica só aceita template de caminho presente no spec, e cada parâmetro de
  caminho é codificado como um segmento único.
- Ferramenta curada nova precisa de um motivo que as genéricas não cobrem (fluxo de vários
  passos ou saída que precisa ser compactada).
- O custo de contexto é requisito: saída compacta e schema sem repetição.
- Transporte é stdio: stdout pertence ao protocolo, nada de `print` no servidor.

## Tarefas: Linear (fixo)

Workspace Linear do mantenedor, time `Labs (LAB)`, projeto `mcp-allquiet`
(id `2ced2ed9-6ea6-4ab0-be1b-1f55bb27f03b`).
Todo trabalho tem card antes de começar. Card vai para In Progress quando o agente
começa, e para Done com o link da PR quando o merge entra. Branch e título da PR levam
o id (`LAB-123`). Texto do card em português simples: o board pode ser mostrado ao cliente.
Contribuidor externo não precisa de card.

## Padrões de código (fixo)

- Functions 4-20 lines, files under 500 lines, one responsibility per function and module.
- Names specific and unique (<5 grep hits). Avoid `data`, `handler`, `Manager`.
- Explicit types: no `any`, no `Dict`, no untyped functions. No duplication.
- Early returns, max 2 indentation levels. Errors include the offending value and expected shape.
- Comments say WHY, never WHAT. Keep existing comments on refactor. Cite issue/SHA when a
  line exists because of a bug. Docstring on public functions: intent + one usage example.
- Every new function gets a test, every bug fix a regression test. Mock external I/O with
  named fakes. Tests F.I.R.S.T. Single command: `uv run pytest`.
- Inject dependencies by parameter, wrap third-party libs behind a thin owned interface.
- Follow the framework's conventions, small modules over god files.
- Formatter: `uv run ruff format`. Logging: structured JSON, here none yet (when added,
  stderr only).

## Continuous Learning (fixo)

Mistake, wrong assumption, failed command or user correction → find the root cause. If it
will recur, add one concise rule: errors go to "Gotchas" here, feature knowledge to `docs/`.
Improve an existing rule instead of duplicating it. Skip one-off incidents. Over ~150 lines:
move feature knowledge to `docs/` and consolidate.
