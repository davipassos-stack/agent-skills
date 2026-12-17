# Plano de lançamento na Kiwify — "IA para Pequenos Negócios em 10 Passos"

Versão 1 · 16/12/2026 · Responsáveis: CMO (marketing), CFO (números), Data Analyst (métricas)

## Resumo

| | |
|---|---|
| **Objetivo** | Validar que o ebook vende com uma página própria e checkout Kiwify, antes de investir em anúncios |
| **Meta de validação** | 30 vendas nos primeiros 30 dias e conversão da página ≥ 2% |
| **Duração** | 6 semanas: 2 de preparação, 1 de aquecimento, 1 de abertura, 2 de teste de anúncios |
| **Orçamento** | R$ 300 em anúncios (só na fase 4, e só se a página converter) |
| **Preço** | R$ 37 · preço de lançamento de R$ 27 por 7 dias, com data de fim real |
| **Canais** | Rede pessoal e WhatsApp, Instagram orgânico, parceiros com link de afiliado, anúncio pago de teste |

A meta é de **validação**, não uma previsão de faturamento: ainda não existem dados de conversão deste produto. Ela foi escolhida por ser alcançável só com rede pessoal e conteúdo orgânico, e grande o bastante para medir a conversão da página.

## Números por venda (CFO)

Taxa usada: **8,99% + R$ 2,49 por venda aprovada**, confirmada na central de ajuda oficial da Kiwify em 16/12/2026 (sem mensalidade e sem taxa em reembolsos ou chargebacks). Impostos não estão incluídos (dependem do enquadramento, a definir com contador).

| Cenário | Preço | Líquido por venda (antes de impostos) |
|---|---|---|
| Preço cheio | R$ 37 | R$ 31,18 |
| Preço de lançamento | R$ 27 | R$ 22,08 |
| Order bump sozinho | R$ 17 | R$ 12,98 |
| Venda por afiliado (40% de comissão, hipótese) | R$ 37 | R$ 18,71 para o produtor |
| Média com order bump aceito por 20% dos compradores | R$ 37 + bump | R$ 33,78 |

**Regras de decisão:**
- **Custo máximo por venda em anúncio (CAC):** R$ 31 empata; **meta de CAC ≤ R$ 15**, para sobrar pelo menos metade da receita.
- **Recebimento:** Pix e boleto em 2 dias e cartão em 15 dias corridos, segundo a central de ajuda da Kiwify. Não gastar em anúncio dinheiro que ainda não caiu.
- **Reembolso:** o direito de arrependimento é de 7 dias. Separar mentalmente o dinheiro das vendas da última semana até o prazo passar.

## Fase 1 · Preparação (D-14 a D-8)

### Na Kiwify
- [ ] Criar a conta. (Já conferido na central de ajuda: taxa 8,99% + R$ 2,49; cupons de 1% a 95% com validade; order bump com comissão de afiliado; inclusão manual de alunos gratuita. Ainda conferir no painel: pixel e regras do marketplace de afiliados.)
- [ ] Cadastrar o produto: PDF de 45 páginas, capa (`pagina-de-vendas/assets/capa.png`), descrições (`descricao-kiwify.md`), R$ 37, garantia de 7 dias.
- [ ] Criar o **cupom de lançamento** `LANCAMENTO27` com **27% de desconto** (R$ 37 → R$ 27,01), válido de D0 a D+6, no painel do produto (Configurações → cupons). Na abertura, o botão da página usa o link com o cupom já aplicado: `https://pay.kiwify.com.br/SEU-LINK?coupon=LANCAMENTO27`. Em D+7, voltar o link sem cupom.
- [ ] Configurar o e-mail de entrega e o e-mail de suporte (davinevesoliveirapassos5@gmail.com).
- [ ] **Fazer uma compra de teste** com seu próprio cartão ou Pix, receber o PDF, pedir o reembolso e confirmar que tudo funciona.

### Página de vendas
- [ ] Colar o link do checkout em `CHECKOUT_URL` (fim do `index.html`).
- [ ] Preencher o e-mail de contato em `privacidade.html` e, se for exibir, CPF ou CNPJ no rodapé.
- [ ] Publicar a pasta `pagina-de-vendas/` em uma hospedagem gratuita de site estático (por exemplo GitHub Pages, Netlify ou Vercel) e, se possível, com domínio próprio.
- [ ] Colocar o endereço da página no cadastro do produto na Kiwify.
- [ ] Criar links com UTM para cada canal (ex.: `?utm_source=whatsapp`, `?utm_source=instagram`, `?utm_source=parceiro-nome`), para saber de onde veio cada venda.

### Produto do order bump: "30 dias de posts prontos" (R$ 17)
- [x] Produzido: `produto/ia-pequenos-negocios/order-bump/dist/30-Dias-de-Posts-Prontos.pdf` (15 páginas, 90 posts para alimentação, beleza e serviços).
- [ ] Cadastrar como order bump no checkout do ebook (texto em `produto/ia-pequenos-negocios/order-bump/descricao-kiwify.md`).

### Desafio 30 Dias (fidelização)
- [x] **Produzir o Nível 2 antes de D0** (feito em 16/12/2026; falta o teste dos prompts no ChatGPT e no Gemini). Ele é o prêmio do desafio e já aparece no ebook e na página. Se não ficar pronto, tirar o desafio do ebook e da página até ficar (detalhes em `fidelizacao/desafio-30-dias.md`).
- [ ] Criar o formulário do desafio no Google Forms e colocar os links do formulário e da planilha no e-mail de entrega da Kiwify.
- [ ] Gerar o PDF com o link: `LINK_DESAFIO="https://..." node build/build.mjs`.

### Jurídico (pendências do parecer)
- [ ] Conversa com contador: vender como pessoa física ou com CNPJ, CNAE e emissão de nota.
- [ ] A política de privacidade diz hoje que a página não tem pixel nem formulário. **Se a fase 4 usar pixel da Meta ou do Google, ou se a isca digital coletar contatos, atualizar a política antes.**

### Leitores beta (também cumpre o teste de leitura da especificação)
- [ ] Enviar o PDF de graça para 10 a 20 donos de pequenos negócios da sua rede, pedindo em troca uma opinião sincera em 7 dias.
- [ ] Perguntar: o que foi mais útil, o que ficou confuso, se aplicaria algo na semana, e **se autorizam publicar a opinião com nome e tipo de negócio**.
- [ ] Usar na página **só depoimentos reais e autorizados**. Nada de depoimento inventado ou "baseado em".

## Fase 2 · Aquecimento (D-7 a D-1)

O melhor marketing deste livro é **usar o método dele em público**.

- **Instagram (3 posts + stories diários):**
  - D-7: "Testei a IA em uma oficina, uma padaria e um salão. O que deu resultado e o que não deu." (carrossel)
  - D-5: vídeo curto mostrando um prompt do kit funcionando ao vivo ("Custo da demora" ou "Auditor de conversa").
  - D-3: "Os 5 números que todo pequeno negócio deveria olhar toda semana" (carrossel com o painel).
  - Stories: bastidores da produção, enquete "você já usou IA no seu negócio?", caixinha de perguntas.
- **Isca digital pelo WhatsApp:** "Mande QUERO que eu te envio grátis o passo 2 e 10 prompts". Quem pede entra numa lista de transmissão, **com aviso claro de que vai receber a mensagem de lançamento e pode sair a qualquer momento**. Isso coleta números de telefone, então a política de privacidade precisa ser atualizada antes.
- **Lista de aviso:** mensagem pessoal (não em massa) para conhecidos que têm negócio, avisando que o livro sai em D0 com preço de lançamento.
- **Parceiros:** convidar 5 a 10 pessoas que falam com pequenos empresários (contadores, consultores, donos de grupos de comerciantes do bairro) para divulgar com link de afiliado e comissão de 40%. A Kiwify pode exigir um volume mínimo de vendas antes de listar o produto no marketplace público de afiliados; o convite direto não depende disso, mas **confirmar as regras de afiliação no site oficial**.

## Fase 3 · Abertura (D0 a D+6)

| Dia | Ação | Canal |
|---|---|---|
| D0 | Mensagem de abertura com link e preço de R$ 27 até D+6 | Lista do WhatsApp, rede pessoal |
| D0 | Post e stories de abertura | Instagram |
| D0 | Envio do kit de divulgação aos parceiros (textos, imagens, links) | WhatsApp |
| D+2 | Post com um prompt do kit e o resultado dele | Instagram |
| D+3 | Mensagem com uma pergunta frequente respondida ("preciso pagar alguma IA?") | Lista do WhatsApp |
| D+4 | Depoimento real de leitor beta (se autorizado) | Instagram |
| D+6 | Último dia do preço de lançamento | Lista do WhatsApp, stories |
| D+7 | Preço volta para R$ 37 | Kiwify |

Regras:
- O preço de R$ 27 **acaba de verdade** em D+6. Não prorrogar: escassez falsa é propaganda enganosa.
- Responder pessoalmente todas as dúvidas de quem chamou. Anotar as perguntas: elas viram conteúdo e entram no FAQ.
- Mensagens só para quem pediu ou para conhecidos, nunca em massa para listas compradas.

## Fase 4 · Teste de anúncios (D+8 a D+21)

**Só começa se a página converteu ≥ 2% na abertura** (vendas ÷ visitas únicas). Se ficou abaixo disso, a prioridade é melhorar a página, não comprar tráfego.

- **Orçamento:** R$ 300 em 14 dias (cerca de R$ 20 por dia), em um único canal. Sugestão: anúncios da Meta (Instagram e Facebook) para donos de pequenos negócios da sua região.
- **Criativos:** 3 versões, mudando uma coisa por vez (o método do livro): vídeo do prompt funcionando, carrossel do painel e depoimento real.
- **Regras de parada:**
  - Depois de R$ 100 gastos sem nenhuma venda: pausar e revisar criativo e página.
  - Depois de R$ 150 gastos, se o custo por venda estiver acima de R$ 31: pausar.
  - Se o custo por venda ficar abaixo de R$ 15: manter e aumentar o orçamento aos poucos (no máximo 20% a cada 3 dias).
- **Antes de ligar:** instalar o pixel e **atualizar a política de privacidade**, citando a política da Meta e/ou do Google.

## Métricas (painel do lançamento)

| Métrica | Como medir | Meta |
|---|---|---|
| Visitas únicas na página | Hospedagem ou ferramenta de análise | Base para a conversão |
| Cliques no botão de compra | UTM ou eventos | — |
| Conversão da página | Vendas ÷ visitas únicas | ≥ 2% |
| Vendas por canal | UTM e relatório da Kiwify | Saber qual canal funciona |
| Aceite do order bump | Bumps ÷ vendas | ≥ 15% |
| Reembolsos | Relatório da Kiwify | ≤ 5% |
| Custo por venda nos anúncios | Gasto ÷ vendas do anúncio | ≤ R$ 15 |
| Satisfação | Pesquisa de 4 perguntas aos compradores em D+14 | Nota média ≥ 4,5 de 5 |

O `data-analyst` faz o relatório semanal para o CEO toda segunda-feira.

## Depois dos 30 dias

| Resultado | Decisão |
|---|---|
| Meta batida e anúncios com custo por venda ≤ R$ 15 | Aumentar anúncios aos poucos e abrir o marketplace de afiliados quando a Kiwify permitir |
| Meta batida, anúncios caros | Crescer pelo orgânico e por parceiros; testar outra página ou outro público |
| Meta não batida, conversão baixa | Reescrever a página (promessa, preço, prova) antes de qualquer investimento |
| Muita procura e pouca compra | Testar preço e oferta: kit maior, order bump diferente |

Próximas oportunidades, depois da validação: versão curta do livro na Amazon para ganhar visibilidade, e um segundo produto de maior valor (por exemplo, um curso curto aplicando o kit), decisão do CEO.

## Textos prontos

**Abertura (WhatsApp, D0):**
> Oi, [nome]! Saiu o meu ebook *IA para Pequenos Negócios em 10 Passos*. É um guia prático para usar IA gratuita no atendimento, no marketing e nas vendas, e medir o que realmente melhorou. Tem 30 prompts essenciais e um plano de 30 dias. Até [dia D+6] está por R$ 27: [link com UTM]. Se tiver qualquer dúvida, me chama aqui.

**Lembrete do último dia (WhatsApp, D+6):**
> Passando só para avisar: hoje é o último dia do preço de lançamento do *IA para Pequenos Negócios em 10 Passos* (R$ 27). Amanhã volta para R$ 37. [link]

**Convite a parceiro:**
> Oi, [nome]! Lancei um ebook prático de IA para pequenos negócios, sem promessas milagrosas: é um método para medir resultados com ferramentas gratuitas. Como você conversa com muitos donos de negócio, queria te convidar para indicar com link de afiliado, com 40% de comissão. Posso te mandar o livro para você avaliar antes?

**Legenda de abertura (Instagram):**
> Mais da metade dos pequenos negócios já usou IA (Sebrae, 2026). Mas usar não é o mesmo que ter resultado. Escrevi um guia para mudar isso: 5 números para acompanhar, 30 prompts essenciais e um plano de 30 dias, só com ferramentas gratuitas. Link na bio.

## Riscos

| Risco | Como reduzir |
|---|---|
| Taxas e regras da Kiwify diferentes das usadas aqui | Confirmar no site oficial na fase 1 e refazer a tabela do CFO |
| Página com pouca visita na abertura | Rede pessoal e parceiros primeiro; não depender de anúncio |
| Depoimentos insuficientes | Leitores beta na fase 1; nunca inventar depoimento |
| Pendências jurídicas (fiscal, privacidade) | Resolver na fase 1; sem elas, não abrir as vendas |
| Prompts falharem no ChatGPT ou no Gemini | Rodar o checklist de `produto/ia-pequenos-negocios/testes-prompts.md` antes de D0 |
