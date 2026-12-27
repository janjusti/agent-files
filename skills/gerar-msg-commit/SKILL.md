---
name: gerar-msg-commit
description: >-
  Gera mensagens de commit ou PR no idioma apropriado ao repositório. Use para pedidos
  de mensagem e como base para a skill commitar. Esta skill não executa Git
  de escrita; para criar commits, use a skill commitar.
---

# Gerar mensagem de commit

Esta skill prepara mensagens e não executa `git add`, `git commit`, amend,
`git push` ou criação de PR. Pode salvar a preferência de idioma na configuração
local do repositório conforme a seção Idioma. Em pedidos de mensagem, apresente o resultado
conforme o cliente. Quando chamada pela skill `commitar`, prepare a mensagem
para o diff staged e retorne o controle a ela; as regras de apresentação ao
usuário não encerram o fluxo de implementação.

## Idioma

1. Se o usuário indicar um idioma, use-o para o pedido, sem alterar a preferência
   do repositório, salvo se ele pedir explicitamente para alterá-la.
2. Caso contrário, leia `git config --local --get commit.language`. Se houver
   preferência válida, use-a sem consultar o histórico ou a visibilidade.
3. Sem preferência válida, examine os subjects de commits recentes com
   `git log -20 --format=%s`. Desconsidere subjects cujo idioma não seja
   identificável com segurança. Se ao menos cinco subjects forem reconhecíveis
   e pelo menos 80% deles estiverem no mesmo idioma, use esse idioma e salve-o
   com `git config --local commit.language <idioma>` (por exemplo, `en` ou
   `pt-BR`). Use o histórico apenas para identificar o idioma, não como fonte
   do conteúdo da mensagem de commit.
4. Se não houver predominância clara ou histórico suficiente, use inglês para
   repositório público e português brasileiro para repositório local ou privado,
   quando essa informação já estiver disponível. Não consulte a rede para
   determinar a visibilidade; a existência de um remote não a comprova. Se ela
   for desconhecida, use português brasileiro para o pedido. Não salve uma
   preferência inferida apenas desse padrão.

`commit.language` é uma convenção desta skill, local a cada repositório; worktrees
do mesmo repositório normalmente compartilham essa configuração. Se não for
possível salvá-la, use o idioma identificado e prossiga sem interromper o pedido.

Aplique o idioma escolhido ao título e ao corpo, inclusive no modo PR. Preserve
prefixos Conventional Commits, nomes próprios e termos técnicos apropriados.

## Modo (default vs PR)

**Default — mensagem de commit.** Pedido genérico usa só o **pendente**
(ainda não commitado).

**Mensagem de PR — só se o usuário pedir** (mensagem/descrição/body/título
de PR, “gerar PR” como texto). Sem esse pedido, não gerar texto de PR.

Não misturar os dois modos, salvo o usuário pedir os dois.

## Fonte: pendente (modo commit)

1. `git status` e `git diff --cached` — se houver staged, descrever **só
   o staged**.
2. Sem staged: `git diff` (working tree).
3. Não usar `git log` da branch como fonte da mensagem de commit.

Sem mudança pendente: uma linha avisando. Não inventar mensagem.

## Fonte: PR (só se pedida)

Base: `origin/main`, senão `origin/master`, senão
`git rev-parse --abbrev-ref @{upstream}`.

```bash
git log --no-merges --format='%H %s' <base>..HEAD
git diff <base>...HEAD
```

Ignorar staged/unstaged, a menos que o usuário peça para incluir.

## Apresentação da mensagem

Adapte a apresentação ao destinatário, independentemente do nome da CLI:

- Para um agente orquestrador ou para a skill `commitar`, retorne a mensagem
  completa em texto simples, sem rótulos nem cercas, e retome o fluxo solicitado.
- Para uma interface de texto literal, retorne somente a mensagem completa,
  com uma linha em branco entre título e corpo, pronta para copiar.
- Para um chat com Markdown, apresente duas versões copiáveis, na ordem: só
  título e título + corpo. Use rótulos curtos fora de um bloco para cada versão.
- Siga um formato explicitamente solicitado pelo usuário ou pelo agente
  orquestrador. Sem mudanças pendentes, informe isso sem inventar mensagem.

## Regras da mensagem

Não incluir: comentário sobre a tarefa, diff cru, lista de arquivos,
contagem de linhas, meta.

- Conventional Commits no **commit** (`feat:`, `fix:`, `refactor:`,
  `docs:`, `test:`, `chore:`, …)
- Subject ≤ 50 caracteres, sem capitalizar a primeira letra, sem
  pontuação no fim
- Nos subjects de commit e títulos de PR no estilo Conventional Commits,
  começar com um verbo no imperativo, adequado ao idioma escolhido. Em português,
  usar o imperativo afirmativo de **tu**, sem escrever o pronome. Conjugar o
  verbo em vez de copiar a forma no infinitivo. Exemplos em português:
  `avisar` → `avisa`, `orientar` → `orienta`, `expor` → `expõe`,
  `corrigir` → `corrige`, `manter` → `mantém`. Preservar os acentos e
  conferir a conjugação quando o verbo for irregular. Em inglês, usar o
  imperativo, por exemplo `add`, `fix` ou `update`.
- Body em parágrafo contínuo (sem wrap de coluna), curto, sem repetir
  o subject

## Links dos commits principais (modo PR)

No detalhamento do PR, links Markdown para os commits principais.
**Só git local.** Não usar `gh`.

```bash
git remote get-url origin
git log --no-merges --format='%H %s' <base>..HEAD
```

Remote → `owner/repo`:

- `git@github.com:owner/repo.git`
- `https://github.com/owner/repo.git`
- `ssh://git@github.com/owner/repo.git`

URL: `https://github.com/<owner>/<repo>/commit/<sha-40>`

Host do remote se não for `github.com`. SHA ainda não enviado: gerar
a URL mesmo assim (abre depois do `push`).

Principais = feat, fix, refactor de desenho. Omitir merges, `fixup!`,
`squash!`, `wip`, `temp`, typos, formatação, "address review" se o
commit principal já existe. Teto 3–7; mesmo tema → um.

```markdown
- [feat: adiciona busca de itens](https://github.com/owner/repo/commit/abc123def456...)
```

Modo commit: sem links. Só título de PR: sem links.

## Não redundar o GitHub

Não copiar arquivos, +/- de linhas, `git diff --stat`, lista de paths
nem dump de SHAs. Detalhamento de PR = **por quê** + **links**.

## Exemplos

Commit — chat com Markdown:

````markdown
Só título

```
feat: adiciona busca de itens
```

Título + corpo

```
feat: adiciona busca de itens

permite filtrar itens pelo nome
```
````

Commit — texto literal ou retorno a um agente:

```text
feat: adiciona busca de itens

permite filtrar itens pelo nome
```

PR — chat com Markdown (só se pedido):

````markdown
Só título

```
feat: adiciona busca de itens
```

Título + corpo

```
feat: adiciona busca de itens

permite filtrar itens pelo nome e mantém os resultados consistentes após alterações

- [feat: adiciona busca de itens](https://github.com/owner/repo/commit/a1b2c3d4e5f6789012345678901234567890abcd)
```
````
