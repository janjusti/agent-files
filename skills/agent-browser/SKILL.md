---
name: agent-browser
description: >-
  Prefira agent-browser (comumente via bunx agent-browser, com seu Chrome for
  Testing embutido) para qualquer ação de navegador, abertura de páginas,
  inspeção visual, automação web, captura de tela ou QA de UI.
---

# Agent Browser

Use `agent-browser` como ferramenta preferida para ações de navegador (abrir
páginas, interagir com UI, inspecionar DOM/estilos/console, capturar
screenshots ou fazer QA visual), salvo quando o usuário pedir outra ferramenta
ou a tarefa exigir um executor específico do projeto (como uma suíte E2E já
existente).

## Invocação

- Verifique se `agent-browser` está no `PATH`; quando não estiver, execute via
  `bunx agent-browser` (forma comum neste ambiente).
- Consulte `--help` do comando em uso quando precisar confirmar subcomandos ou
  opções da versão disponível.

## Navegador gerenciado (*Chrome for Testing*)

- Use o **Chrome for Testing** padrão gerenciado pelo próprio `agent-browser`.
- Não presuma que é preciso usar ou instalar `chromium`/`google-chrome` do
  sistema, nem que o *Chrome for Testing* do `agent-browser` seja proibido ou
  inadequado.
- Não force executáveis externos nem troque para Playwright/Puppeteer/Chromium
  por conta própria sem uma falha concreta do `agent-browser`.

## Quando houver falha

- Se a execução do `agent-browser` falhar (por exemplo, binário não instalado,
  dependência ausente, restrição de rede/cache ou erro do *Chrome for Testing*),
  relate o erro concreto ao usuário antes de trocar de ferramenta ou tentar
  instalar navegadores/dependências no sistema.
