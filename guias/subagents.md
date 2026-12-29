# Delegação sob demanda

## Escolha do agente

Use a CLI pedida ou, se omitida, a atual. Prefira subagents nativos quando
atenderem ao pedido. Use `hc` para outra CLI, quando solicitado ou quando
precisar de uma sessão independente para aplicar as opções pedidas, respeitando
as permissões e restrições do ambiente. Ao usá-lo, consulte `hc --skill` e siga
as orientações da versão instalada, respeitando as escolhas e os limites deste
guia e do usuário. Para opções específicas não cobertas pelo manual, consulte a
ajuda da CLI escolhida.

Aplique modelo e esforço apenas à sessão delegada. Para cada opção omitida,
mantenha o padrão do cliente de destino. Confira as opções na versão instalada.
Se uma opção pedida estiver indisponível, informe a limitação e peça uma
alternativa antes de substituí-la.

Cada CLI precisa de autenticação, permissões e contexto adequados; não presuma
que a sessão delegada herde o contexto ou as restrições do agente principal.
Se o mecanismo escolhido não estiver disponível, use outro mecanismo permitido
que atenda ao pedido ou informe a limitação, sem contornar restrições do ambiente.

## Divisão do trabalho

- Mantenha as decisões compartilhadas e a consolidação com o agente principal.
  Delegue investigações independentes, implementação por componente ou revisão
  do resultado. Se as etapas forem dependentes, execute-as em sequência.
- Dê a cada agente o contexto necessário, o escopo de leitura ou edição e a
  entrega esperada. Proíba nova delegação salvo pedido explícito do usuário.
- Combine as interfaces antes de editar em paralelo. Evite edições concorrentes
  nos mesmos arquivos e siga as regras de branch e worktree do `AGENTS.md`.
- Confira os resultados e as alterações, resolva divergências e informe o que
  foi concluído e o que ficou pendente.

## Acompanhamento no Canvas

Use a skill `herdr-canvas` para acompanhar o trabalho em um quadro adequado,
salvo se o usuário dispensar o Canvas. Dimensione cards, dependências e
verificações à tarefa; registre nos marcos relevantes responsabilidades,
decisões, resultados e bloqueios para facilitar a retomada. Não presuma que o
vínculo com um terminal salve o histórico ou os resultados do subagent. Para
delegações simples, crie cards de verificação e ciclos quando agregarem valor,
em vez de exigi-los por padrão. Vincule um card ao terminal do agente apenas
quando houver um endereço identificável; caso contrário, registre no card a
responsabilidade e o resultado. Para este fluxo de delegação, estas orientações
prevalecem sobre os padrões gerais da skill quanto à criação de verificações,
ciclos e vínculos de terminal.

Se o Canvas estiver indisponível ou o quadro adequado for ambíguo, continue o
trabalho possível com os meios acessíveis, preserve o contexto e informe a
limitação. Esclareça o destino com o usuário quando necessário.

## Esgotamento de cota

Se um subagent ficar indisponível por esgotamento de cota, use o backup ou a
ordem de backups já definidos pelo usuário. Se não houver backup definido ou
os backups disponíveis também esgotarem a cota, pergunte ao usuário qual usar.
Enquanto aguarda, continue o trabalho que não depender dessa escolha e preserve
o contexto e os resultados já obtidos. Não troque de provedor ou modelo por conta
própria nem repita tentativas de forma indefinida.
