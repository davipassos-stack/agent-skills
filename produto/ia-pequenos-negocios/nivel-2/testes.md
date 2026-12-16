# Testes do Nível 2

Data: 16/12/2026

## Planilhas

As 4 planilhas foram geradas com dados de teste (`python3 planilhas/gerar_planilhas.py <pasta> --teste`), recalculadas no LibreOffice e comparadas com valores calculados à mão. **38 de 38 conferências corretas**, nenhuma célula com erro. As versões em branco (entregues ao cliente) também foram recalculadas sem nenhum erro.

| Planilha | Caso de teste | Esperado | Resultado |
|---|---|---|---|
| Precificação por canal | Custo direto R$ 10 + 30 min a R$ 10/h + fixo R$ 3.000 ÷ 1.000 un. | Custo total R$ 18,00 | ✅ |
| | Balcão (3%), imposto 6%, margem 20% | Preço mínimo R$ 25,35 | ✅ |
| | Aplicativo (27%) | Preço mínimo R$ 38,30 | ✅ |
| | Aplicativo, preço atual R$ 35 | Margem real 15,6% | ✅ |
| Curva ABC | 10 produtos, total R$ 18.000 | 5 itens A (82,2%), 3 B, 2 C; ordenação correta | ✅ |
| Fluxo de caixa | Jan–Abr, saldo inicial R$ 5.000 | Saldo em abril R$ 12.000 | ✅ |
| | Projeção com média de fev–abr e ajuste de −R$ 2.000 no 2º mês | Saldos R$ 13.666,67 · R$ 13.333,33 · R$ 15.000,00 | ✅ |
| Régua de reativação | 5 clientes, hoje = 31/03/2027, ciclo 30 dias | Faixas no prazo / até 30 / 31–60 / mais de 60; cliente sem autorização não recebe | ✅ |

Os exemplos numéricos do texto do módulo 3 (R$ 38,30 e R$ 25,35) batem com a planilha.

## Prompts

Os prompts do Nível 2 (playbooks e 50 avançados) foram revisados com os mesmos critérios do kit do livro (clareza, contexto, formato, uso real e exclusividade) e executados em um único modelo (Claude). Regras aplicadas: contas sempre como fórmulas; prompts que tocam saúde, contratos ou impostos indicam revisão por profissional; prompts com dados de clientes usam totais ou códigos.

**Pendente:** repetir o teste no ChatGPT e no Gemini (versões gratuitas), como no checklist de `../testes-prompts.md`.

## Recursos das ferramentas (módulo 1)

Informação de dezembro de 2026, de comparativos de terceiros: projetos disponíveis nos planos gratuitos do Claude e do ChatGPT, com limites; recursos de personalização do Gemini em mudança. O texto traz a data e o plano B (colar as instruções), que funciona em qualquer ferramenta. **Conferir nas centrais de ajuda antes do lançamento.**
