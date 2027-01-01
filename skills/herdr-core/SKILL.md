---
name: herdr-core
description: >-
  Use para delegar e acompanhar subagents pelo Herdr via hc, inclusive entre
  Codex, Antigravity (agy) e OpenCode, ou para responder ao agente principal.
---

# Herdr Core

Use o resumo abaixo para operações rotineiras. Só execute `hc --skill` quando
houver erro, flag desconhecida, dúvida de protocolo ou atualização do `hc` —
evita reinjetar o manual inteiro após cada compactação.

## Comandos essenciais

- `hc templates` — lista templates/modelos locais prontos antes de iniciar.
- `hc run --bg --name <nome> --cwd <dir> <template|cmd> "<brief>"` — inicia
  subagent em segundo plano.
- `hc wait --children all --timeout 600` (ou `--children any --timeout 600`) —
  faz uma espera única longa; evita polling curto (o default é `180`s).
- `hc send <t> "<texto>"` — envia ajustes/continuação ao mesmo subagent.
- `hc read <t> | tail -n 15` — checagem curta; use `hc read <t>` completo
  (sem `--lines` altos) apenas em `blocked`, `error` ou necessidade real.
- `hc ls` / `hc get <t>` / `hc kill <t>` — status e encerramento.

Respeite a autorização da tarefa e o [guia de delegação](../../guias/subagents.md).
Para particularidades das CLIs e templates locais, consulte [providers.md](references/providers.md).
