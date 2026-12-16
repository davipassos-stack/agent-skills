# Decisões com os seus dados

Seu negócio já produz dados todos os dias: vendas da maquininha, pedidos, agenda, caixa. Este módulo mostra como transformar esses dados em quatro decisões práticas, usando as planilhas que acompanham este material e a IA como intérprete.

## Antes de tudo: de onde vêm os dados

| Dado | Onde costuma estar | Como exportar |
|---|---|---|
| Vendas por produto | Sistema de caixa (PDV) ou app da maquininha | A maioria permite baixar relatório em planilha ou CSV; procure por "relatórios" ou "exportar" |
| Vendas por dia e horário | App da maquininha, extrato do Pix, sistema de caixa | Relatório de transações por período |
| Entradas e saídas | Extrato bancário, caderno, app de controle | Extrato em planilha; caderno: digite uma vez por semana |
| Agenda | App de agenda ou planilha de agendamentos | Exportar ou contar por semana |

Se o seu controle é no caderno, comece pelo mais simples: **uma semana de vendas por produto**, digitada na planilha de curva ABC. Já dá para decidir muita coisa.

## A regra de ouro dos dados

::: {.box .warn}
**Para a IA, só totais e códigos.** Antes de colar qualquer tabela em uma ferramenta de IA, retire nomes, telefones, CPFs e endereços. Use totais por produto, por dia, por categoria, ou códigos (CLIENTE 1, CLIENTE 2). As planilhas deste material já foram montadas assim.
:::

## Decisão 1: em quais produtos focar (curva ABC)

**Planilha:** Curva-ABC.xlsx

A curva ABC mostra que, na maioria dos negócios, **poucos produtos respondem pela maior parte do faturamento**. A planilha ordena seus produtos pelo faturamento e classifica:

- **A**: os produtos que, somados, chegam a 80% do faturamento. São o coração do negócio: nunca podem faltar, merecem destaque e atenção ao preço.
- **B**: os próximos, até 95%. Importantes, mas secundários.
- **C**: o restante. Ocupam espaço, estoque e tempo, e vendem pouco.

**Como usar:** cole na aba "Dados" o nome do produto, a quantidade vendida e o faturamento do período (um mês é um bom começo). A aba "Curva ABC" ordena e classifica sozinha.

Depois, peça a leitura:

::: {.box .prompt}
Esta é a minha curva ABC do mês: [cole a tabela com produto, faturamento, participação e classe]. Me diga em linguagem simples: (1) quantos produtos são A e quanto do faturamento eles representam, (2) quais itens C eu poderia tirar, simplificar ou transformar em combo com um item A, (3) um teste de duas semanas para aumentar a venda de um item A, com o número do painel que devo acompanhar. Não recomende tirar nada sem considerar que alguns itens C atraem clientes.
:::

::: {.box .tip}
**Cuidado com os itens C**

Nem todo item C deve sair. Alguns atraem clientes que depois compram itens A (o café barato que traz o cliente da padaria). Antes de tirar, observe se ele costuma vir junto de outros itens.
:::

## Decisão 2: quanto cobrar em cada canal

**Planilha:** Precificacao-por-Canal.xlsx

Vender no balcão, no WhatsApp e em aplicativo de entrega tem custos diferentes. A planilha calcula, para cada produto:

- o **custo total por unidade** (custo direto + tempo de trabalho + parte das despesas fixas);
- o **preço mínimo** em cada canal para atingir a margem que você quer, considerando as taxas daquele canal e os impostos;
- a **margem real** com o preço que você pratica hoje em cada canal.

A fórmula do preço mínimo é a mesma que um consultor usaria:

> **Preço mínimo = (custo total + taxa fixa do canal) ÷ (1 − taxa % do canal − impostos % − margem desejada %)**

Exemplo da planilha: um bolo com custo total de R$ 18, vendido em um aplicativo com taxa de 27%, imposto de 6% e margem desejada de 20%, precisa custar pelo menos R$ 18 ÷ (1 − 0,27 − 0,06 − 0,20) = **R$ 38,30**. No balcão, com taxa de cartão de 3%, o mínimo cai para **R$ 25,35**.

Os percentuais de imposto dependem do seu enquadramento: **confirme com o seu contador**.

## Decisão 3: quando reforçar a equipe e quando divulgar

Com as vendas por dia da semana e por faixa de horário, você descobre os **picos** e os **vales**. Monte uma tabela simples com os totais (sem dados de clientes) e peça:

::: {.box .prompt}
Estas são as vendas (em quantidade de atendimentos) por dia da semana e faixa de horário nas últimas 4 semanas: [cole a tabela de totais]. Identifique os 3 maiores picos e os 3 maiores vales. Para os picos, sugira como organizar a equipe e a produção. Para os vales, sugira 2 ações de divulgação para testar, cada uma com o número do painel que devo acompanhar. Marque tudo como hipótese a testar.
:::

**Previsão de produção (padarias, confeitarias, restaurantes):** com as vendas de cada produto por dia da semana, uma média das últimas 4 semanas do mesmo dia da semana já é uma boa previsão. Na planilha:

> **Previsão de sexta = média das últimas 4 sextas**
> =MÉDIA(vendas das 4 últimas sextas)

Se sobrar com frequência, produza 5% a 10% abaixo da média e veja se faltou. Anote a sobra e a falta por duas semanas antes de ajustar de novo.

## Decisão 4: o caixa dos próximos 3 meses

**Planilha:** Fluxo-de-Caixa-com-Projecao.xlsx

A planilha tem uma aba de **lançamentos** (data, entrada ou saída, categoria, forma de pagamento e valor) e uma aba de **resumo** que soma tudo por mês. A projeção dos próximos 3 meses usa a **média dos últimos 3 meses fechados** de entradas e saídas, e mostra o saldo previsto mês a mês.

É uma projeção simples, de propósito: serve para responder "vou ter dinheiro para pagar o 13º, a reforma ou o estoque de fim de ano?". Ajuste à mão os meses que você sabe que serão diferentes (datas fortes, férias, contas anuais).

::: {.box .prompt}
Este é o resumo mensal do meu caixa (entradas, saídas e saldo) e a projeção dos próximos 3 meses: [cole]. Tenho previstos estes gastos extras: [ex.: 13º em dezembro, IPVA em janeiro]. Me diga em qual mês o caixa fica mais apertado, quanto eu deveria guardar por mês a partir de agora para cobrir isso e 3 perguntas para levar ao meu contador. Mostre as contas como fórmulas para eu conferir.
:::

## Bônus: a régua de reativação

**Planilha:** Regua-de-Reativacao.xlsx

Você coloca cada cliente com um **código** (não o nome), a data do último atendimento, o ciclo normal de volta (ex.: 30 dias para corte de cabelo) e se ele **autorizou receber mensagens**. A planilha calcula há quantos dias ele não volta, em qual faixa está (no prazo, 30, 60 ou 90 dias além do ciclo) e qual mensagem mandar, **só para quem autorizou**.

Guarde a correspondência entre código e nome em um lugar separado, só seu (pode ser a própria lista de contatos do WhatsApp Business, com a etiqueta "Reativar").

## Resumo do módulo

Quatro decisões, quatro planilhas: foco de produtos (curva ABC), preço por canal, picos e vales, e caixa projetado. A IA interpreta; a planilha calcula; você decide e mede no painel.
