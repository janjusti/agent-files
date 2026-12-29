# Delegação sob demanda

## Escolha do agente

Use a CLI pedida ou, se omitida, a atual. Prefira subagents nativos quando
atenderem ao pedido. Use `hc` para outra CLI, quando solicitado ou quando
precisar de uma sessão independente para aplicar as opções pedidas.

Aplique modelo e esforço apenas à sessão delegada. Para cada opção omitida,
mantenha o padrão do cliente de destino. Confira as opções na versão instalada.
Se uma opção pedida estiver indisponível, informe a limitação e peça uma
alternativa antes de substituí-la.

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

## Sessões via hc

Consulte `hc --skill`. Inicie cada CLI interativamente com `hc run --bg`, nome
único e `--cwd` explícito. Se necessário, resolva o executável com `command -v`.

- Inicie o Codex com `--no-daemon`. Para modelo e esforço, use `--model` e
  `-c 'model_reasoning_effort="<nível>"'` quando pedidos.
- No OpenCode interativo, use `/models` e confira a variante antes de enviar a tarefa.
- No Antigravity (`agy`), use `--model` e `--effort` quando pedidos.

Confirme a entrega da tarefa inicial. Para acompanhar e obter o resultado,
use `hc wait` e `hc read`. Após conferir o retorno, encerre e remova apenas
os terminais que criou para a tarefa.


## Esgotamento de cota

Se um subagent ficar indisponível por esgotamento de cota, use o backup ou a
ordem de backups já definidos pelo usuário. Se não houver backup definido ou
os backups disponíveis também esgotarem a cota, pergunte ao usuário qual usar.
Enquanto aguarda, continue o trabalho que não depender dessa escolha e preserve
o contexto e os resultados já obtidos. Não troque de provedor ou modelo por conta
própria nem repita tentativas de forma indefinida.
