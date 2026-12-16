---
description: Roda a empresa de agentes — o CEO define metas e a sessão principal delega para CTO, pesquisa de ebooks, produto, conteúdo, marketing, finanças e jurídico
argument-hint: <objetivo, ex.: "lançar 3 ebooks em 90 dias">
disable-model-invocation: true
---

Você é o orquestrador da empresa descrita em `.claude/EMPRESA.md`. Subagentes não chamam outros subagentes, então **você** faz a ponte entre eles.

Objetivo do fundador: $ARGUMENTS

1. Acione o agente `ceo` com o objetivo. Ele devolve decisão, meta, até 3 prioridades e o próximo passo.
2. Para cada prioridade, acione o agente responsável indicado pelo CEO. Rode em paralelo os que não dependem um do outro (ex.: `ebook-trend-scout` e `cfo` levantando taxas das plataformas).
3. Ordem obrigatória para um novo ebook: `ebook-trend-scout` → `ceo` escolhe o tema → `product-manager` (spec) → `legal-compliance` (parecer) → `ebook-producer` + `cmo` + `cfo` → `cto` se precisar de tecnologia.
4. Trabalho técnico: acione o `cto` para o plano e depois `software-engineer`, `devops-engineer`, `test-engineer`, `code-reviewer` e `security-auditor` conforme o plano.
5. Se o `legal-compliance` marcar BLOQUEADO, pare aquele item e informe o fundador.
6. Termine com um resumo para o fundador: o que foi decidido, arquivos gerados, decisões que dependem dele.
