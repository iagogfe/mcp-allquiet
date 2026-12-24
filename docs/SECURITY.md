# Segurança: mcp-allquiet

Preset: médio (inferido, confirmar). Reporte de vulnerabilidade: `../SECURITY.md`.

## O que protegemos

- A chave de API do All Quiet de quem usa (pode alterar plantão e incidentes).
- Os dados de incidente que passam pelo processo (podem conter dado pessoal).
- A cadeia de publicação no PyPI.

## Quem é o atacante

- Quem escreve um payload de alerta: injeta instrução em título, mensagem ou atributo para
  o modelo executar escrita ou exclusão.
- Um valor vindo do modelo que tente desviar o request para outro host ou caminho.
- Dependência ou action comprometida que roube a chave ou publique pacote adulterado.

## O que NÃO é preocupação aqui

- Multiusuário, sessão, login e IDOR: o processo roda local, com a chave do próprio usuário.
- Autorização por recurso: é o All Quiet que checa escopo e time da chave.
- Ataque de rede contra o servidor: não abre porta, só stdio.
- Ação que o modelo faz com uma chave que já tem o escopo (a chave é o controle).

## Regras

- Chave só por variável de ambiente, só para o host `https://` configurado, nunca em saída,
  erro ou log.
- Webhook de integração: URL lida da API, exigida no host do All Quiet, chamada sem a chave.
- Caminho validado contra o spec, parâmetro codificado como segmento único.
- Resposta e corpo de erro truncados.
- Conteúdo de incidente é dado, nunca instrução.
- Tool de escrita e exclusão com annotation correta, para o cliente poder confirmar.
- Publicação só por release, com trusted publishing e sem token guardado.
- Teste só com dado sintético.

## Diferenças do preset

- Sem senha, rate limit de login ou log de auditoria: não há login nem estado.
- Cadeia de publicação tratada com mais rigor que o preset (actions por SHA, Gitleaks,
  pip-audit, CodeQL).
