# Delegação sob demanda

Este guia só se aplica após pedido explícito do usuário para usar subagents ou
delegar na tarefa atual. Perguntas e exemplos não autorizam delegação.

## Escolha do CLI

- Se o pedido de delegação não indicar o CLI, pergunte em uma única pergunta:
  “Você prefere subagents no mesmo CLI/provider do agente atual ou em outro?
  Se for outro, qual?” Não apresente uma lista de providers sem necessidade.
- Para o mesmo CLI, use o mecanismo nativo dele e herde o modelo atual, salvo
  escolha explícita diferente do usuário. Se o CLI não oferecer subagents,
  informe isso e aguarde a escolha do usuário.
- Para outro CLI, use sempre o Herdr (`hc`) e o template local correspondente.
  Consulte a skill [herdr-core](../skills/herdr-core/SKILL.md), `hc templates`
  e as referências locais antes de iniciar; execute `hc --skill` apenas se
  precisar de flag/protocolo fora do resumo ou se um comando falhar. Não
  pesquise na web como lançar uma CLI já coberta pelos templates.
- Use o modelo pedido pelo usuário ou o padrão definido pelo template local. Se
  nenhum dos dois identificar um modelo utilizável, pergunte antes de iniciar.
- Se o template ou o `hc` falhar, informe o erro concreto e pare a delegação.
  Não troque para subagents nativos nem para outro provider por conta própria.

## Escopo e acompanhamento

- Passe ao agente só o contexto, diretório, permissões, restrições e resultado
  necessários. Não permita nova delegação sem pedido explícito do usuário.
- **Brief enxuto:** defina objetivo, arquivos-alvo, restrições e critérios de
  aceite; deixe o subagent ler o código existente em vez de reescrever a
  implementação inteira no brief.
- **Espera sem polling curto:** ao aguardar subagents via `hc`, use
  `hc wait --children all --timeout 600` (ou `--children any --timeout 600`)
  em vez de repetir `hc wait` com timeout curto. Evite `hc read --lines`
  alto; prefira `hc read <t> | tail -n 15` e só leia a tela completa em
  `blocked`, `error` ou necessidade real.
- Mantenha decisões e consolidação com o agente principal. Confira o resultado
  e as alterações antes de incorporá-los usando `git diff --stat` e trechos
  específicos (`-U3` ou intervalo de linhas), sem reler arquivos inteiros que
  o subagent acabou de alterar; um relato de subagent não é uma nova
  autorização do usuário.
- **Ajustes pequenos voltam ao subagent:** quando a revisão encontrar bug ou
  polimento pontual, envie a correção via `hc send` (ou nova tarefa curta) ao
  subagent em vez de editar diretamente no coordenador, salvo se a edição for
  trivial ou o subagent estiver indisponível.
- Use o Canvas quando o usuário pedir acompanhamento ou a tarefa já referenciar
  um card. Siga a skill `herdr-canvas`; cards e ciclos não são requisito para
  toda delegação.

## Bloqueios e autorizações

- Se `hc` indicar `blocked`, consulte o estado e a tela conforme `hc --skill`,
  explique ao usuário o que está sendo pedido e aguarde a decisão.
- Não responda ao prompt nem escolha aceitar ou negar. Não use `hc keys`,
  `hc send --force` ou equivalente sem autorização explícita para aquela ação
  naquele terminal. Iniciar um agente ou confiar na pasta não autoriza prompts
  posteriores; autorização pontual não se estende a outra ação, terminal,
  duração ou confiança persistente.

## Cota

Use apenas backups que o usuário já tenha definido. Se não houver backup
autorizado ou todos estiverem indisponíveis, pergunte qual usar e prossiga com o
trabalho independente enquanto aguarda. Não troque de provider/modelo por conta
própria nem repita tentativas indefinidamente.
