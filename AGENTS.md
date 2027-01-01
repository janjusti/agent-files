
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

Por padrão, trabalhe na branch atual do checkout existente, com uma
implementação ativa por repositório, para preservar o fluxo local de testes e
hot reload. Crie uma branch própria somente quando a demanda claramente
precisar de mais de um commit (ou quando solicitado pelo usuário). Confira o
estado do checkout antes de trocar de branch e preserve alterações existentes.
Use worktree separado quando houver necessidade de paralelismo ou outro motivo
concreto para isolamento, considerando a viabilidade de testar nesse ambiente.
Não transfira alterações preexistentes para outro worktree sem autorização; se
o fluxo não for viável, preserve o contexto e informe a limitação.

Use a skill `commitar` para checkpoints, pedidos explícitos de commit e
finalização. Crie checkpoints automáticos apenas quando houver benefício
concreto para versionar ou recuperar etapas. Um pedido de apenas gerar mensagem
usa `gerar-msg-commit` e não autoriza criar um commit.

Não faça push neste fluxo. Não use amend, reescreva histórico existente,
descarte mudanças ou integre a branch de implementação sem autorização. Ao
concluir, apresente o resultado e validações; quando houver branch de destino,
solicite aprovação antes de integrar a implementação a ela.

# Subagents

Trabalhe no agente atual por padrão. Só use subagents e leia
`~/.agents/guias/subagents.md` quando o usuário pedir explicitamente delegação
ou uso de subagents na tarefa atual. Perguntas e exemplos não autorizam esse
uso.

# Navegador

Para ações de navegador, prefira `agent-browser` e siga a skill `agent-browser`
antes de recorrer a Chromium do sistema, Playwright ou outra ferramenta.
