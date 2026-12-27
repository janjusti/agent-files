---
name: commitar
description: >-
  Cria commits locais para implementação e checkpoints, sem push. Use quando
  um commit local for solicitado ou ajudar no versionamento de uma tarefa.
  Usa gerar-msg-commit para preparar a mensagem.
---

# Commit local

Use esta skill para criar commits locais de implementação ou checkpoints.
Um pedido apenas de mensagem usa `gerar-msg-commit` e não cria commit.
Não faça push, crie PR, use amend ou reescreva histórico neste fluxo.

1. Confira repositório, branch, worktree e `git status`; examine as mudanças
   relevantes. Prefira uma branch e worktree próprios para tarefas que se
   beneficiem de isolamento. Preserve alterações preexistentes e não as
   transfira para outro worktree sem autorização.
2. Verifique o index antes de adicionar arquivos. Se houver mudanças staged,
   use exclusivamente o que já está staged: não acrescente mudanças unstaged
   ou arquivos novos. A seleção pode ter sido feita manualmente pelo usuário;
   inspecione o diff staged e preserve a seleção. O commit a consumirá do index.
3. Se o index estiver vazio, por padrão selecione todas as mudanças do working
   tree, incluindo arquivos novos não ignorados e exclusões. Antes de adicioná-las,
   examine o status e o conteúdo, e não inclua segredos ou artefatos indevidos.
   Não force a inclusão de arquivos ignorados.
4. Em checkpoints automáticos de implementação, inclua apenas mudanças da
   tarefa cuja origem e escopo estejam claros. Se o conjunto selecionado contiver
   mudanças alheias ou incertas, ou houver segredos ou artefatos indevidos, não
   altere silenciosamente a seleção: interrompa o commit e informe a limitação.
   Em pedidos explícitos de commit, siga a seleção padrão acima, salvo escopo
   diferente indicado pelo usuário; se houver segredos ou artefatos indevidos,
   interrompa e informe. Não crie commit se não houver mudanças apropriadas.
5. Confira o diff staged completo. Use `gerar-msg-commit` para criar uma
   mensagem em português baseada nesse diff; identifique etapas incompletas.
   Crie o commit local e confira o resultado. Informe branch, identificador do
   commit e testes pendentes ou com falha no relato da tarefa.

Não descarte alterações nem integre a branch de implementação sem autorização.
Ao concluir a implementação, apresente as alterações e verificações e solicite
aprovação antes de integrar à branch de destino.
