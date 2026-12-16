# Teste do Kit de 100 prompts

Data: 16/12/2026 · Responsável: produção editorial (Claude)

## Como foi testado

Cada prompt foi executado com a mesma **ficha de negócio de teste** (abaixo), e a resposta foi avaliada em 5 critérios, de 0 a 2 cada (máximo 10):

| Critério | Pergunta |
|---|---|
| Clareza | A IA entende a tarefa sem perguntar de volta? |
| Contexto | Os colchetes pedem as informações certas para a resposta não sair genérica? |
| Formato | A resposta vem no tamanho e no formato prontos para usar (WhatsApp, planilha, tabela)? |
| Uso real | O dono do negócio usaria a resposta quase sem editar? |
| Exclusividade | O prompt vai além do que qualquer lista grátis da internet oferece, ligando a IA ao método do livro (medir, testar, decidir)? |

Regra: nota menor que 7, ou prompt genérico que qualquer lista grátis oferece → **substituído**. Os demais foram mantidos e, quando a resposta saiu sem formato ou genérica, reescritos.

**Limite deste teste:** os prompts foram executados em um único modelo (Claude). A especificação pede teste em pelo menos 2 ferramentas gratuitas. Falta repetir o teste no ChatGPT e no Gemini, com o checklist do final deste arquivo.

### Ficha de teste usada

> Meu negócio: Oficina do Jorge, mecânica de bairro em Campinas (SP). O que vendo: revisão (R$ 350 a R$ 600), troca de óleo (R$ 180), freios, suspensão. Cliente típico: 30 a 60 anos, carro com mais de 5 anos, desconfia de oficina. Diferencial: explico o problema com foto antes de fazer. Tom: direto e honesto, sem termo técnico sem explicar. Canais: WhatsApp e Google. Não fazer: prometer prazo sem ver o carro.

Para prompts de padaria e salão, foram usadas as fichas da Padaria da Ana e do Studio Lúcia, descritas no livro.

## Resultado

| | Quantidade |
|---|---|
| Mantidos, com ajustes de contexto, formato ou ligação com o painel | 70 |
| Substituídos por prompts novos e exclusivos | 30 |
| **Total no kit final** | **100** |
| Prompts exclusivos (marcados com ★ no livro) | 44 |

## Problemas encontrados no kit original

1. **Contas feitas pela IA.** Prompts como "sugira combos com preço e economia, mostrando as contas" geraram contas plausíveis, mas que precisavam de conferência. **Correção:** todos os prompts com dinheiro agora pedem as **fórmulas da planilha**, não o resultado.
2. **Respostas sem formato.** Prompts sem tamanho definido (ex.: "explique este termo") vieram longos demais para WhatsApp. **Correção:** limite de linhas ou formato em todos.
3. **Prompts genéricos.** Hashtags, bio, cartaz, tradução e correção ortográfica funcionaram, mas são o que qualquer lista grátis oferece e não ligam a IA ao resultado. **Correção:** substituídos.
4. **Risco jurídico ou de informação inventada.** "Liste os 10 erros mais comuns em [tipo de negócio]" trouxe generalidades sem fonte; "modelo de recibo" toca em obrigação fiscal que depende do enquadramento. **Correção:** substituídos.
5. **Risco de privacidade.** Uma primeira versão do prompt de anonimização pedia para colar os dados de clientes na IA para ela anonimizar, o que já expõe os dados. **Correção:** virou o prompt 99, que gera fórmulas para mascarar os dados na própria planilha, antes de qualquer uso de IA.

## Prompts do kit original que foram substituídos (30)

| Original | Motivo |
|---|---|
| 5 legendas com tons diferentes · ideias de bastidores · hashtags · bio do Instagram | Genéricos; sem ligação com resultado |
| Perguntas frequentes para o Google · categorias do perfil · cartaz de avaliação | Baixo impacto ou dependem de informação que a IA inventa |
| Reescrever mais simpático · recusar pedido · nomes de atalhos | Triviais ou já cobertos por outros |
| Nomes de produtos · "Sobre nós" · informações faltantes · linguagem simples · avisos de vitrine | Genéricos; unificados nos prompts 52 e 56 |
| Aniversário · surpreender clientes | Baixo impacto; trocados por réguas de reativação e boas-vindas |
| Anúncio de vaga (versão antiga) · escala genérica · "10 erros comuns" | Genéricos ou sem fonte; escala virou "escala pelos horários de pico" |
| Correção ortográfica · explicar termo · recibo · tradução | Triviais ou com risco fiscal |
| SWOT · comparação com concorrentes · novos produtos | Respostas genéricas sem dados do negócio; trocados por curva ABC, prospecção local e parcerias |

## Prompts novos (exclusivos)

Diagnóstico de onde a IA dá retorno, painel, leitura semanal, planejamento de teste, teste A/B de mensagem, decisão com dados, revisão do mês, meta realista, relatório para equipe, custo da demora, post que gera conversa, um vídeo em cinco peças, conteúdo a partir de perguntas reais, divulgação de horário fraco, auditoria do perfil no Google, "por que nós" sem inventar, recuperar cliente insatisfeito, auditor de conversa, combate às faltas, tempo de resposta, "vi mais barato", por que não fechou, análise dos motivos de perda, prospecção local, cliente oculto do catálogo, linguagem do cliente, curva ABC, margem mínima do combo, desconto que vale a pena, reativação por tempo sem comprar, boas-vindas, pesquisa de satisfação que vira ação, preço por canal, previsão de produção, escala pelos horários de pico, parcerias locais, melhore meu prompt, tire a "cara de IA", checagem de fatos, checklist de privacidade, mascarar dados, conselheiro crítico.

## Gabaritos para conferir as respostas com contas

Use estes casos ao repetir o teste no ChatGPT e no Gemini. Se a fórmula da IA não chegar a estes valores, o prompt ou a resposta precisa de ajuste.

| Prompt | Dados de teste | Resultado correto |
|---|---|---|
| 63 · Desconto que vale a pena | Margem de 40%, desconto de 10% | Lucro por unidade cai de R$ 40 para R$ 30 (em produto de R$ 100); é preciso vender **33,3% a mais** para manter o lucro |
| 10 · Custo da demora | 40 orçamentos/mês, ticket médio R$ 350 | Cada 1 ponto percentual de conversão vale **R$ 140/mês** |
| 62 · Margem mínima do combo | Custos R$ 4 + R$ 6 + R$ 3, margem mínima de 30% | Preço mínimo = custo ÷ (1 − margem) = **R$ 18,57** |

## Checklist para o teste nas outras ferramentas

Para cada ferramenta (ChatGPT e Gemini, versões gratuitas):

- [ ] Colar a ficha de teste e rodar os 44 prompts com ★ e mais 10 prompts comuns sorteados.
- [ ] Anotar a nota de 0 a 10 de cada um, com os mesmos critérios.
- [ ] Conferir os 3 gabaritos acima.
- [ ] Marcar qualquer prompt em que a ferramenta recusou, inventou dado ou ignorou o formato.
- [ ] Ajustar no `manuscrito/05-kit.md` e gerar o PDF de novo.

## Versão 2 do kit (dezembro de 2026): 50 prompts essenciais

- 44 prompts vêm do kit testado acima, sem mudança de conteúdo (só renumerados). O antigo nº 95 trocou a menção à fórmula "P.C.T.F." pelas quatro perguntas do capítulo 2.
- 6 prompts são novos e **ainda não passaram pela rubrica de teste**: Primeira conversa, Ficha por áudio, Caderno para planilha, Passo a passo no celular, Perguntas que a busca com IA faz e Isso é golpe?. Testar antes do lançamento nas ferramentas gratuitas (Meta AI, ChatGPT e Gemini), em especial o de foto, que depende de a ferramenta aceitar imagem.

## Versão 2.1 do kit (dezembro de 2026): 30 prompts essenciais

O kit foi reduzido de 50 para os 30 prompts mais úteis para quem está começando. Critérios de escolha: ligação com o painel de 5 números, uso toda semana e risco de erro caro (dinheiro, golpe, dados de clientes).

Todos os 30 foram **reescritos** com o mesmo padrão: campos entre colchetes para o contexto, pedido de formato fixo, "não invente" e "[CONFERIR]" para o que faltar, e fórmulas do Planilhas Google em português sempre que há dinheiro. Cada um ganhou uma linha "Quando usar".

- 25 vêm de prompts do kit testado (mesma tarefa, texto novo).
- 5 vieram dos prompts novos da versão 2.0, que nunca tinham sido testados: Primeira conversa, Ficha por áudio, Do caderno para a planilha, O que a busca com IA pergunta e Isso é golpe?. O "Passo a passo no celular" saiu do kit.
- **Nenhum dos 30 textos novos passou ainda pela rubrica nas ferramentas gratuitas.** Antes do lançamento, rodar os 30 no Meta AI, no ChatGPT e no Gemini com a ficha de teste, anotar nota de 0 a 10 e ajustar o que recusar, inventar dado ou ignorar o formato. Atenção especial ao nº 3 (precisa de ferramenta que aceite foto) e aos nº 5, 23, 24 e 25 (fórmulas: conferir se funcionam colando no Planilhas Google).
