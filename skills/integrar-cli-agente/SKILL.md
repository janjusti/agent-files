---
name: integrar-cli-agente
description: Integra ou revisa uma CLI de agentes com as instruções, skills e proteções compartilhadas em ~/.agents.
---

# Integrar CLI de agente

Use quando o usuário pedir para integrar, reparar ou revisar uma CLI de agentes
com a configuração compartilhada. Mantenha `~/.agents/AGENTS.md` como fonte das
instruções globais, `~/.agents/skills/` das skills e `~/.agents/hooks/` dos
scripts compartilhados. Use `references/clientes.md` como ponto de partida para
encontrar documentação, não como registro do estado de uma máquina.

1. Identifique a CLI, sua versão e configurações existentes; consulte a
   documentação oficial atual e, quando disponível, a da versão instalada.
   Se não puder consultá-la, informe a limitação e não presuma compatibilidade.
2. Descubra os locais globais suportados para skills e instruções e os
   mecanismos de permissão ou hooks. Verifique conflitos e precedência com
   regras antigas, configurações de projeto, links e cópias existentes.
3. Configure os apontamentos exigidos pela CLI, preferindo links e referências
   às fontes compartilhadas. Preserve configurações e hooks existentes. Só
   adapte cópias quando o cliente não puder consumir a fonte e registre-as.
4. Configure a proteção de publicação remota conforme os mecanismos do cliente,
   sem bloquear operações locais de add, commit e branch. Adapte o contrato de
   entrada e saída dos hooks; não suponha que formatos entre CLIs sejam iguais.
   Não execute push ou publicação reais para testar.
5. Valide descoberta de skills e instruções, e bloqueio e permissões dos casos
   relevantes. Automatize as verificações somente quando houver confiança
   suficiente de que os comandos são seguros e de que o teste é adequado ao
   cliente e à versão. Prefira sessão nova ou ambiente isolado, diagnósticos
   documentados e comandos inofensivos; não execute push real. Na dúvida, não
   automatize: informe a limitação e os caminhos de validação manual. Distinga
   teste de script ou configuração de teste real da integração no cliente. Não
   alegue que uma etapa manual foi concluída.
6. Informe na resposta a versão identificada, as configurações alteradas, as
   fontes consultadas, as verificações, limitações e aprovações ou ativações
   pendentes. Não registre estado específico da máquina em `references/clientes.md`
   nem afirme garantia de bloqueio para caminhos indiretos.
7. Se houver verificações que dependam de interface, confiança do hook ou ação
   do usuário, explique o que falta e ofereça orientações manuais. Se o usuário
   quiser, consulte a documentação oficial da CLI e da versão aplicável e forneça
   passos seguros, com resultados esperados e links. Quando uma dessas ações for
   necessária para ativar a proteção, informe isso diretamente sem aguardar que
   o usuário peça instruções. Não peça ao usuário para fazer testes que o agente
   possa executar automaticamente com confiança suficiente na segurança e na
   adequação do teste.

Não substitua nem remova configurações alheias sem examinar seu conteúdo e
preservar seu propósito. Respeite instruções do usuário e permissões da sessão.
