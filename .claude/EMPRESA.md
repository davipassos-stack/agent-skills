# Empresa de agentes — venda de ebooks

Agentes do Claude Code em `.claude/agents/`, carregados automaticamente ao abrir este repositório. Para rodar a empresa inteira: `/empresa <objetivo>`. Para falar com um agente específico: peça "use o agente cto para…".

## Organograma

```
                         Fundador (você)
                              │
                             CEO
   ┌──────────┬───────────┬───┴──────┬──────────┬──────────────┐
  CTO   Product Manager   CMO       CFO    Legal & Compliance  Data Analyst
   │          │
   │   ┌──────┴─────────────┐
   │  Ebook Trend Scout   Ebook Producer
   │
   ├── Software Engineer
   ├── DevOps Engineer
   ├── Test Engineer         (agents/test-engineer.md)
   ├── Code Reviewer         (agents/code-reviewer.md)
   ├── Security Auditor      (agents/security-auditor.md)
   ├── Web Performance Auditor (agents/web-performance-auditor.md)
   └── Accessibility Auditor (agents/accessibility-auditor.md)
```

| Agente | Arquivo | Papel |
|---|---|---|
| ceo | `.claude/agents/ceo.md` | Visão, metas, prioridades, decisões |
| cto | `.claude/agents/cto.md` | Stack, arquitetura, plano técnico, time técnico |
| ebook-trend-scout | `.claude/agents/ebook-trend-scout.md` | Encontra ebooks/nichos em alta com evidências e score |
| product-manager | `.claude/agents/product-manager.md` | Specs de ebook, oferta e funcionalidades |
| ebook-producer | `.claude/agents/ebook-producer.md` | Escreve, revisa e monta PDF/EPUB |
| cmo | `.claude/agents/cmo.md` | Posicionamento, copy, canais, lançamento |
| cfo | `.claude/agents/cfo.md` | Preço, margem, orçamento, projeções |
| legal-compliance | `.claude/agents/legal-compliance.md` | Direitos autorais, LGPD, CDC, políticas |
| data-analyst | `.claude/agents/data-analyst.md` | Métricas, funil, A/B, relatório semanal |
| software-engineer | `.claude/agents/software-engineer.md` | Implementação |
| devops-engineer | `.claude/agents/devops-engineer.md` | CI/CD, hospedagem, domínio, monitoramento |

Os auditores técnicos (testes, revisão, segurança, performance, acessibilidade) já existiam em `agents/` e são reaproveitados pelo CTO.

## Fluxo de um novo ebook

1. `ebook-trend-scout` → `pesquisa/ebooks-em-alta-<data>.md` (top 5 com score)
2. `ceo` escolhe o tema
3. `product-manager` → `produto/<slug>/spec.md`
4. `legal-compliance` → `juridico/<slug>-parecer.md` (precisa estar APROVADO)
5. `ebook-producer` → manuscrito + PDF/EPUB; `cfo` → preço; `cmo` → plano de lançamento
6. `cto` → loja/checkout/entrega (de preferência uma plataforma pronta)
7. `data-analyst` → relatório semanal para o CEO

## Regra de ouro

Só vendemos conteúdo autoral, PLR com licença de revenda verificada ou domínio público com valor agregado. Revender ebook de terceiros sem licença é pirataria. O `legal-compliance` bloqueia esses casos.
