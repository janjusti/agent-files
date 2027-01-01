---
name: commitar
description: >-
  Cria commits locais, sem push, quando solicitados ou como checkpoints úteis
  de uma implementação contínua. Usa gerar-msg-commit para preparar a mensagem.
---

# Commit local

Use esta skill para criar commits locais de implementação ou checkpoints.
Um pedido apenas de mensagem usa `gerar-msg-commit` e não cria commit.
Não faça push, crie PR, use amend ou reescreva histórico neste fluxo.

Se houver pedido de commit e o diretório não pertencer a um repositório Git,
informe que não é possível criar o commit e pergunte se o usuário quer
inicializar um repositório local ou indicar outro diretório, salvo se já tiver
autorizado uma dessas opções. Não inicialize um repositório sem autorização.
Continue o trabalho independente da escolha enquanto aguarda. Sem pedido de
commit, a ausência de Git não torna obrigatória a criação de um repositório.

Em uma implementação contínua, avalie se checkpoints intermediários trazem
benefício concreto para versionamento ou recuperação. Quando trouxerem, crie
os commits locais necessários autonomamente, inclusive múltiplos checkpoints,
sem pedir aprovação para cada um. Não crie commit automático apenas por concluir
uma alteração pontual, uma etapa ou a implementação; aguarde pedido explícito
ou invocação da skill. Checkpoints podem estar incompletos: identifique isso na
mensagem e relate testes pendentes ou com falha. A quantidade e o momento ficam
a critério do agente, sem commits para etapas que não justifiquem checkpoint.

1. Confira repositório, branch, checkout e `git status`. Por padrão, prossiga na
   branch atual do checkout existente, com uma implementação ativa por
   repositório. Crie uma branch própria somente quando a demanda claramente
   precisar de mais de um commit (ou quando solicitado). Em um pedido apenas de
   commit, preserve a branch e a seleção existentes. Antes de trocar de branch,
   avalie alterações locais e outros processos que usem os arquivos; preserve o
   contexto e não transfira mudanças preexistentes sem autorização. Se não for
   seguro trabalhar ali, use isolamento adequado ou informe o impedimento.

   Use worktree separado quando paralelismo ou outro motivo concreto justificar
   isolamento. Prefira um diretório persistente fora do checkout, respeitando
   orientações do usuário ou projeto; quando viável, use uma pasta irmã como
   `<repositório>.worktrees/<tarefa>`, sem sobrescrever caminhos existentes.
   Reserve `/tmp` para trabalho descartável. Para testar uma aplicação nesse
   worktree, confira se os serviços observam seus arquivos e se portas, nomes,
   volumes e dados permitem convivência segura. Prefira mecanismos existentes;
   se necessário, avalie configuração local temporária. Se não for possível
   testar isoladamente, informe a limitação e valide de outra forma adequada.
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
   mensagem baseada nesse diff e escolher o idioma; identifique etapas incompletas.
   Crie o commit local e confira o resultado. Informe branch, identificador do
   commit e testes pendentes ou com falha no relato da tarefa.

Não descarte alterações nem integre uma branch de implementação sem autorização.
Ao concluir a implementação, apresente as alterações e verificações e, quando
houver branch própria, solicite aprovação antes de integrar à branch de destino.

## Finalização da branch e do worktree

Após a integração aprovada, preserve a branch local por padrão. Ao finalizar uma
implementação, confira as branches locais integradas à branch de destino. Se a
lista parecer extensa, pode sugerir uma limpeza em lote, no máximo uma vez por
conversa e sem interromper o trabalho em andamento. Apresente as candidatas para
revisão; exclua da sugestão branches de origem incerta ou com trabalho a preservar.

Remova branches somente com autorização para as branches identificadas. Antes de
remover cada uma, confira sua origem, se há trabalho a preservar e se seu último
commit é ancestral da branch de destino com
`git merge-base --is-ancestor <branch-da-tarefa> <branch-de-destino>`. Se a
verificação falhar ou não puder ser concluída, preserve a branch e informe:
integrações por squash ou cherry-pick, por exemplo, podem incorporar mudanças
sem preservar essa ancestralidade. A verificação comprova a relação no histórico,
mas não que alterações posteriores tenham mantido todo o conteúdo integrado.
Depois de retornar com segurança à branch de destino, use `git branch -d`.
Não use remoção forçada nem apague branches alheias.

Se houver worktree próprio, confira também que ele pertence à tarefa e que a
ancestralidade da branch foi comprovada como descrito acima. Inspecione arquivos
não rastreados e ignorados: um `git status` limpo não garante a
ausência de arquivos ignorados. Se houver dados locais de valor ou origem
incerta, preserve-os e informe o impedimento. Se o worktree contiver apenas
arquivos versionados integrados e artefatos reconhecidamente descartáveis da
tarefa, remova-o com `git worktree remove`. Preserve a branch local conforme
as orientações acima.
