
# Commits locais de implementação

Durante uma implementação, o agente pode criar commits locais intermediários
quando ajudarem no versionamento ou na recuperação de etapas. Use a skill
`commitar`, que utiliza `gerar-msg-commit` para preparar a mensagem. Isso vale
independentemente do modo da sessão. Um pedido de apenas gerar mensagem usa
`gerar-msg-commit` e não autoriza criar um commit.

Para tarefas que se beneficiem de isolamento, prefira um worktree próprio em
uma branch separada, baseada na branch de trabalho adequada. Respeite as
alterações existentes. Em checkpoints automáticos, inclua apenas mudanças da
tarefa cuja origem e escopo estejam claros; em pedidos explícitos de commit,
siga a seleção definida pela skill `commitar`. Não transfira alterações preexistentes para outro
worktree sem autorização. Se o isolamento não for viável, preserve o contexto
existente e informe a limitação.

Checkpoints podem representar etapas incompletas: identifique isso na mensagem
e informe testes pendentes ou com falha. Não faça push neste fluxo. Não use
amend, reescreva histórico existente, descarte mudanças ou integre a branch de
implementação sem autorização. Ao concluir, apresente o resultado e validações;
solicite aprovação antes de integrar à branch de destino.

Para integrar ou revisar uma CLI de agentes, use a skill `integrar-cli-agente`.
