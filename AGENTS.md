
# Fluxo de implementação com Git

Confira se a pasta pertence a um repositório Git, inclusive em um diretório pai.
Se não pertencer e a tarefa puder ser feita sem Git, prossiga e informe que o
trabalho não está versionado. Quando Git for necessário para o resultado pedido,
pergunte se o usuário quer inicializar um repositório local ou indicar outro
diretório; enquanto aguarda, avance no que não depender dessa escolha. Pode
sugerir a inicialização quando o histórico trouxer benefício, sem bloquear o
trabalho. Não inicialize um repositório sem autorização do usuário.
Se não for possível verificar o estado do Git, informe a limitação sem presumir
que o repositório não existe. A autorização para inicializar não autoriza, por
si só, incluir arquivos ou criar um commit.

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
concluir, apresente o resultado e validações; quando houver branch de destino,
solicite aprovação antes de integrar a implementação a ela.

# Subagents

Trabalhe no agente atual por padrão. Só leia `~/.agents/guias/subagents.md`
e siga o guia quando o usuário pedir explicitamente o uso de subagents ou
delegação na tarefa atual. Perguntas sobre o recurso e exemplos não autorizam
delegação.

Quando o usuário solicitar subagents ou delegação, use a skill `herdr-canvas`
para acompanhar o trabalho em um quadro adequado, salvo se o usuário dispensar
o Canvas. Dimensione cards, dependências e verificações à tarefa; registre nos
marcos relevantes responsabilidades, decisões, resultados e bloqueios para
facilitar a retomada. Não presuma que o vínculo com um terminal salve o histórico
ou os resultados do subagent. Para delegações simples, crie cards de verificação
e ciclos quando agregarem valor, em vez de exigi-los por padrão.

Se o Canvas estiver indisponível ou o quadro adequado for ambíguo, continue o
trabalho possível com os meios acessíveis, preserve o contexto e informe a
limitação. Esclareça o destino com o usuário quando necessário.
