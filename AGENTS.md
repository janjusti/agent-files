
# Commits locais de implementação

Durante uma implementação contínua, o agente pode criar commits locais
intermediários quando houver benefício concreto para versionar ou recuperar
etapas. Não crie commits automáticos apenas por concluir uma alteração pontual
ou cada passo. Use a skill `commitar` para checkpoints ou quando o usuário
pedir explicitamente um commit ou invocar a skill. Um pedido de apenas gerar
mensagem usa `gerar-msg-commit` e não autoriza criar um commit.

Por padrão, trabalhe em uma branch própria no checkout existente, com uma
implementação ativa por repositório, para preservar o fluxo local de testes e
hot reload. Confira o estado do checkout antes de trocar de branch e preserve
alterações existentes. Use worktree separado quando houver necessidade de
paralelismo ou outro motivo concreto para isolamento, considerando a viabilidade
de testar nesse ambiente. Siga a skill `commitar` para checkpoints e finalização.
Não transfira alterações preexistentes para outro worktree sem autorização; se
o fluxo escolhido não for viável, preserve o contexto e informe a limitação.

Checkpoints podem representar etapas incompletas: identifique isso na mensagem
e informe testes pendentes ou com falha. Não faça push neste fluxo. Não use
amend, reescreva histórico existente, descarte mudanças ou integre a branch de
implementação sem autorização. Ao concluir, apresente o resultado e validações;
solicite aprovação antes de integrar à branch de destino.

Para integrar, reparar ou revisar a integração de uma CLI de agentes com a
configuração compartilhada em `~/.agents`, use a skill `integrar-cli-agente`.
O uso de uma CLI para executar uma tarefa, inclusive com subagents, não exige
essa skill por si só.

# Subagents

Trabalhe no agente atual por padrão. Só leia `~/.agents/guias/subagents.md`
e siga o guia quando o usuário pedir explicitamente o uso de subagents ou
delegação na tarefa atual. Perguntas sobre o recurso e exemplos não autorizam
delegação.
