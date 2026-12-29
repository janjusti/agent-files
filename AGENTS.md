
# Fluxo de implementação com Git

Por padrão, trabalhe em uma branch própria no checkout existente, com uma
implementação ativa por repositório, para preservar o fluxo local de testes e
hot reload. Confira o estado do checkout antes de trocar de branch e preserve
alterações existentes. Use worktree separado quando houver necessidade de
paralelismo ou outro motivo concreto para isolamento, considerando a viabilidade
de testar nesse ambiente. Não transfira alterações preexistentes para outro
worktree sem autorização; se o fluxo não for viável, preserve o contexto e
informe a limitação.

Use a skill `commitar` para checkpoints, pedidos explícitos de commit e
finalização. Crie checkpoints automáticos apenas quando houver benefício
concreto para versionar ou recuperar etapas. Um pedido de apenas gerar mensagem
usa `gerar-msg-commit` e não autoriza criar um commit.

Não faça push neste fluxo. Não use amend, reescreva histórico existente,
descarte mudanças ou integre a branch de implementação sem autorização. Ao
concluir, apresente o resultado e validações; solicite aprovação antes de
integrar à branch de destino.

# Subagents

Trabalhe no agente atual por padrão. Só leia `~/.agents/guias/subagents.md`
e siga o guia quando o usuário pedir explicitamente o uso de subagents ou
delegação na tarefa atual. Perguntas sobre o recurso e exemplos não autorizam
delegação.
