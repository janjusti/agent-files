---
name: eoq
description: Resume respostas do agente conforme o nível de compreensão informado pelo usuário, preservando a fonte em novas versões e aceitando nota de 0 a 10.
---

Resuma em poucas frases a resposta-fonte do agente, sem acrescentar informação. Em nova versão ou correção da nota, reutilize a mesma fonte do `eoq` anterior; nunca resuma um resumo `eoq`. Em pedido novo, use a resposta mais recente do agente que não seja saída desta skill. Se a fonte for ambígua, pergunte qual usar.

A nota de 0 a 10 representa o quanto o usuário entendeu: quanto menor a nota, mais acessível e facilitada deve ser a explicação; quanto maior, mais conhecimento prévio pode ser presumido e mais técnicos os termos podem ser. Referência: 0 = nenhum conhecimento prévio, com analogia curta se ajudar; 5 = linguagem simples com termos explicados; 10 = especialista. Padrão: 5.
