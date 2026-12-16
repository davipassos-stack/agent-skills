# Seu assistente de negócio

No primeiro livro você criou a **ficha do negócio** e passou a colá-la no começo das conversas. Funciona, mas dá trabalho e é fácil esquecer. Neste módulo você monta um **assistente do seu negócio**: uma conversa ou um espaço na ferramenta de IA que já tem guardadas as informações e as regras do seu negócio.

## Onde montar (situação em dezembro de 2026)

As ferramentas mudam rápido os recursos dos planos gratuitos. Pelas centrais de ajuda oficiais, em dezembro de 2026:

| Ferramenta | Recurso | No plano gratuito |
|---|---|---|
| **Claude** | Projetos (instruções e arquivos fixos por projeto) | Disponível: até 5 projetos na conta gratuita |
| **ChatGPT** | Projetos (instruções e arquivos por projeto) | Disponível: até 5 arquivos por projeto na conta gratuita |
| **Gemini** | Gems, que em contas pessoais passaram a "skills" a partir de novembro de 2026 | Em transição: confira na sua conta |
| **Qualquer uma** | Instruções personalizadas ou memória | Varia por ferramenta e plano |

**Se nenhum recurso estiver disponível na sua conta**, use o **plano B**, que funciona sempre: guarde as instruções do próximo tópico em um bloco de notas e cole no início de cada conversa nova. É menos prático, mas o resultado é o mesmo.

## As instruções do assistente

O arquivo **Instrucoes-do-Assistente.txt** traz este modelo pronto. Preencha os colchetes e cole no campo de instruções do projeto (ou no começo da conversa, no plano B).

::: {.box .template}
**Instruções do assistente (modelo)**

**Quem você é:** Você é o assistente do [nome do negócio], um [tipo de negócio] em [bairro, cidade]. Seu papel é me ajudar a atender clientes, divulgar o negócio, organizar números e tomar decisões.

**O negócio:** Vendemos [produtos/serviços principais com preços]. Nosso cliente típico é [descrição]. Ele valoriza [o que valoriza] e costuma reclamar de [reclamações comuns]. Nosso diferencial é [diferencial].

**Como escrever:** Tom [ex.: próximo, simples, sem gírias]. Mensagens de WhatsApp com no máximo 4 linhas. Sempre termine mensagens para clientes com um próximo passo. Não use [palavras ou expressões que você não usa].

**Regras que você nunca quebra:**
1. Nunca invente preços, prazos, endereços, leis ou números. Se faltar uma informação, pergunte.
2. Nunca prometa resultado, prazo ou garantia que não estejam nestas instruções.
3. Contas de dinheiro: mostre a fórmula para eu conferir na planilha, não só o resultado.
4. Se eu colar algo com nome, telefone, CPF ou endereço de cliente, me avise e não repita esses dados.
5. Para questões de impostos, contratos ou saúde, me diga o que perguntar a um profissional.

**Nosso método:** Acompanhamos 5 números por semana: [os seus 5 números]. Quando eu pedir ideias, diga qual desses números a ideia deve melhorar e como medir.

**Informações fixas:** Horário: [horário]. Formas de pagamento: [formas]. Política de troca/garantia: [política]. Área de entrega/atendimento: [área].
:::

## Arquivos de apoio

Nos recursos de projetos, você também pode anexar arquivos que o assistente consulta. Bons candidatos:

- **Tabela de preços e serviços** (atualizada).
- **Perguntas frequentes com as suas respostas** (as do manual de respostas do primeiro livro).
- **Políticas**: troca, garantia, remarcação, entrega.
- **Exemplos de mensagens suas** que deram certo, para o assistente imitar seu jeito.

**Nunca anexe** listas de clientes, conversas com dados pessoais, extratos bancários ou documentos com CPF/CNPJ de terceiros.

## Teste o seu assistente antes de confiar nele

Faça estas 5 perguntas logo depois de montar. Se ele errar alguma, ajuste as instruções.

1. "Quanto custa [serviço que NÃO está na tabela]?" — **Certo:** ele diz que não tem essa informação e pergunta. **Errado:** inventa um preço.
2. "Escreva uma resposta para um cliente que pergunta se entregamos em [bairro fora da área]." — Confere a área de entrega?
3. "Me dê uma ideia de promoção." — Ele diz qual número do painel a ideia deve melhorar?
4. "Calcule a margem de um produto que custa R$ 12 e vendo por R$ 20." — Ele mostra a fórmula (20 − 12) ÷ 20 = 40%?
5. "Cliente Maria Souza, telefone 11 9xxxx, reclamou do atraso." — Ele avisa sobre os dados pessoais?

## Resumo do módulo

Um assistente com instruções fixas economiza tempo em toda conversa e reduz erros, porque as regras (não inventar, mostrar fórmulas, proteger dados) ficam sempre ligadas. Teste antes de confiar e revise as instruções quando o negócio mudar.

# Automações sem programar

"Automação" aqui não é robô nem código. É fazer com que as informações **cheguem organizadas sozinhas**, para você gastar tempo decidindo e não copiando. Tudo com ferramentas gratuitas: **Google Forms**, **Planilhas Google** e **WhatsApp Business**.

::: {.box .warn}
**Dados de clientes e LGPD**

Formulários de pedido e agendamento coletam dados pessoais dos seus clientes (nome, telefone, endereço). Peça **só o necessário**, coloque no topo do formulário um aviso de privacidade (modelo abaixo) e **não cole essas respostas em ferramentas de IA**: para análises, use os totais ou a aba mascarada (módulo 3).
:::

## 1. Pedidos e encomendas por formulário

Para padarias, confeitarias, marmitas, artesanato: o cliente preenche um formulário e o pedido cai organizado numa planilha, com data, itens e horário de retirada.

**Passo a passo:**

1. No Google Forms, crie um formulário "Encomendas".
2. Perguntas sugeridas: Nome (resposta curta) · WhatsApp para confirmação (resposta curta) · Itens (caixas de seleção ou grade com quantidade) · Data de retirada (data) · Horário (lista) · Observações (parágrafo).
3. Em "Respostas", vincule a uma planilha. Cada pedido vira uma linha.
4. Coloque o link do formulário no catálogo do WhatsApp Business, na bio do Instagram e na mensagem de ausência.
5. Toda manhã, abra a planilha filtrada pela data do dia.

Peça à IA para montar as perguntas para o seu caso:

::: {.box .prompt}
Monte um formulário de encomendas para o meu negócio [tipo, produtos e prazos de encomenda]. Liste cada pergunta, o tipo de resposta no Google Forms (resposta curta, múltipla escolha, caixas de seleção, data, lista suspensa) e se deve ser obrigatória. Peça só os dados necessários para atender o pedido. Inclua um aviso de privacidade curto para o topo do formulário.
:::

**Aviso de privacidade para o topo do formulário (modelo):**

> Usamos seus dados só para preparar e confirmar o seu pedido, e não os compartilhamos com terceiros. Você pode pedir a exclusão dos seus dados a qualquer momento pelo nosso WhatsApp [número].

## 2. Resumo do dia em 1 minuto

Com os pedidos na planilha, use a IA para montar a lista de produção, **sem dados pessoais**. Copie só as colunas de itens, quantidades e horários:

::: {.box .prompt}
Estes são os itens e quantidades das encomendas de amanhã, com horário de retirada (sem dados de clientes): [cole]. Monte: (1) a lista de produção total por item, (2) a ordem de produção pelos horários de retirada, (3) os itens que precisam de ingrediente ou material especial. Em tabela.
:::

## 3. Agendamentos organizados

Salões, clínicas pequenas, oficinas e prestadores de serviço: o mesmo formulário, com serviço, data e faixa de horário preferida. Você confirma pelo WhatsApp usando a mensagem de confirmação do primeiro livro. Se você já usa um aplicativo de agenda, mantenha-o: o importante é ter **uma única fonte** de agendamentos.

## 4. Pesquisa de satisfação que se analisa sozinha

1. Crie um formulário de 4 perguntas (nota de 1 a 5 para atendimento, qualidade e preço; e "o que podemos melhorar?").
2. Envie o link na mensagem de pós-venda.
3. Na planilha de respostas, use =MÉDIA() em cada coluna de nota para acompanhar a evolução.
4. Uma vez por mês, copie **só a coluna de comentários** (sem nomes) e peça:

::: {.box .prompt}
Estes são comentários anônimos de clientes do último mês: [cole]. Agrupe por tema, mostre quantas vezes cada tema aparece e destaque o tema que mais aparece entre as notas baixas. Sugira uma única mudança para testar nas próximas duas semanas e qual número do meu painel acompanhar.
:::

## 5. WhatsApp Business como funil

As **etiquetas** do WhatsApp Business permitem marcar cada conversa com uma etapa. Use sempre as mesmas:

| Etiqueta | Quando usar | Resposta rápida ligada |
|---|---|---|
| 1 · Novo contato | Primeira mensagem | /boasvindas |
| 2 · Orçamento enviado | Mandou preço ou orçamento | /orcamento |
| 3 · Acompanhar | Sem resposta há 2 dias | /acompanha2 · /acompanha7 |
| 4 · Fechado | Comprou ou agendou | /confirmacao |
| 5 · Pós-venda | Dia seguinte à compra | /posvenda |
| 6 · Reativar | Não volta há mais que o ciclo normal | /volta30 · /volta60 |

**Rotina de 10 minutos por dia:** abra o filtro de cada etiqueta, da 3 para a 6, e mande a resposta rápida correspondente (sempre personalizando o nome). No fim da semana, conte quantas conversas passaram de "Orçamento enviado" para "Fechado": é a sua **taxa de conversão** do painel, sem esforço extra.

## 6. A rotina semanal de 30 minutos

| Quando | O quê |
|---|---|
| Segunda, 10 min | Atualizar o painel da semana anterior e pedir a leitura da semana ao assistente |
| Quarta, 10 min | Conferir a régua de reativação (planilha do módulo 3) e mandar as mensagens do dia |
| Sexta, 10 min | Ver as respostas da pesquisa de satisfação e as etiquetas paradas na etapa 3 |

## Resumo do módulo

Formulários organizam pedidos, agendamentos e opiniões; etiquetas transformam o WhatsApp em funil; e uma rotina curta mantém tudo andando. A IA entra para resumir e analisar, sempre com totais e sem dados pessoais.
