# Kiwify: passo a passo para cadastrar os 3 produtos

Baseado na Central de Ajuda oficial da Kiwify (consultada em 16/12/2026). Se algum botão tiver mudado de nome, procure o artigo correspondente em ajuda.kiwify.com.br.

**Ordem:** 1) conta → 2) produto do order bump → 3) Nível 2 → 4) ebook principal (por último, porque é nele que você liga o order bump e o cupom).

**Regra que não tem volta:** em todos os produtos, no campo **Entrega do conteúdo**, escolha **"Área de Membros da Kiwify"**. Esse formato não pode ser trocado depois; se errar, é preciso criar outro produto e o link de checkout muda.

---

## 1. Conta

- [ ] Criar a conta em kiwify.com.br com seu CPF (sem CNPJ, como combinado).
- [ ] Financeiro → Dados bancários: cadastrar uma conta **no seu próprio CPF** (conta em outro nome faz o saque falhar).
- [ ] Verificação de identidade: fica disponível depois da primeira venda, em Financeiro → Identidade, com documento (RG ou CNH) e selfie. Dá para cadastrar e vender antes; só o saque espera a verificação (conferido no painel em 17/12/2026).

## 2. Produto "30 Dias de Posts Prontos" (order bump)

- [ ] Menu lateral → **Produtos** → **Criar produto**.
- [ ] Pagamento **único**. Entrega do conteúdo: **Área de Membros da Kiwify**.
- [ ] Nome: `30 Dias de Posts Prontos`. Preço: **R$ 17,00**.
- [ ] Site (obrigatório): por enquanto o link do seu Instagram; troque pelo da página de vendas quando ela estiver no ar.
- [ ] Descrição: copiar de `produto/ia-pequenos-negocios/order-bump/descricao-kiwify.md`.
- [ ] Imagem do produto: `capa-posts.png`. E-mail de suporte: `nevesdavi707@gmail.com`.
- [ ] Salvar.
- [ ] Menu **Área de membros** → abrir a área deste produto → **Adicionar** um módulo "Material" → adicionar conteúdo e anexar `30-Dias-de-Posts-Prontos.pdf` (até 10 arquivos por conteúdo, 100 MB cada).

## 3. Produto "IA para Pequenos Negócios: Nível 2"

- [ ] Produtos → Criar produto → pagamento **único** → entrega **Área de Membros da Kiwify**.
- [ ] Nome: `IA para Pequenos Negócios: Nível 2`. Preço: **R$ 67,00**.
- [ ] Site: Instagram por enquanto. Descrição: `produto/ia-pequenos-negocios/nivel-2/descricao-kiwify.md`.
- [ ] Imagem do produto: `capa-nivel-2.png`. E-mail de suporte: `nevesdavi707@gmail.com`.
- [ ] Área de membros → módulo "Nível 2" → conteúdo com os anexos: `IA-para-Pequenos-Negocios-Nivel-2.pdf` e as 4 planilhas + `Instrucoes-do-Assistente.txt` (ou o ZIP inteiro).
- [ ] Desconto para quem comprou o ebook: nas configurações do Nível 2, ativar o **desconto automático para compradores de outro produto**, escolhendo o ebook e **30%** (R$ 67 → R$ 46,90).
- [ ] Concluintes do Desafio: aba **Alunos** → **Adicionar aluno** → nome, e-mail e grupo de acesso → Adicionar. É grátis e é assim que o prêmio é entregue.

## 4. Produto principal "IA para Pequenos Negócios em 10 Passos"

- [ ] Produtos → Criar produto → pagamento **único** → entrega **Área de Membros da Kiwify**.
- [ ] Nome: `IA para Pequenos Negócios em 10 Passos`. Preço: **R$ 37,00**.
- [ ] Site: Instagram por enquanto. Descrição: `marketing/ia-pequenos-negocios/descricao-kiwify.md`.
- [ ] Imagem do produto: `capa-ebook.png`. E-mail de suporte: `nevesdavi707@gmail.com`.
- [ ] Área de membros → módulo "Ebook" com `IA-para-Pequenos-Negocios.pdf`; módulo "Desafio 30 Dias" com `Planilha-Desafio-30-Dias.xlsx` e o link do formulário do desafio.
- [ ] **Order bump:** nas configurações do produto, seção de order bump → adicionar o produto "30 Dias de Posts Prontos". Coloque o preço (R$ 17) no texto do bump, porque o checkout só mostra o total na hora de pagar.
- [ ] **Cupom de lançamento:** configurações → ativar cupons de desconto → adicionar `LANCAMENTO27`, **27%**, início no dia do lançamento e fim 7 dias depois, aplicado à oferta principal.
- [ ] Salvar e copiar o **link de checkout** na aba **Links**.

## 5. Depois de cadastrar

- [ ] Mandar o link de checkout para colar na página de vendas (`CHECKOUT_URL` no `index.html`).
- [ ] Fazer uma compra de teste para conferir o e-mail de entrega, o acesso à área de membros e o order bump.
- [ ] Quando a página estiver no ar, trocar o campo "Site" dos 3 produtos pelo endereço dela.

## Fontes

- Como cadastrar o seu produto: https://ajuda.kiwify.com.br/pt-br/article/como-cadastrar-o-seu-produto-1lxh5g7/
- Como criar uma área de membros: https://ajuda.kiwify.com.br/pt-br/article/como-criar-uma-area-de-membros-1l4ndbp/
- Como adicionar módulos e conteúdos: https://ajuda.kiwify.com.br/pt-br/article/como-adicionar-modulos-e-conteudos-60gk9g/
- Como anexar arquivos: https://ajuda.kiwify.com.br/pt-br/article/como-anexar-arquivos-1ivx4yd/
- Como funcionam os order bumps: https://ajuda.kiwify.com.br/pt-br/article/como-funcionam-os-order-bumps-1bb22bl/
- Cupons de desconto: https://ajuda.kiwify.com.br/pt-br/article/cupons-de-desconto-l808xv/
- Verificação de identidade: https://ajuda.kiwify.com.br/pt-br/article/verificacao-de-identidade-1xd4l9m/
- Como alterar a minha conta bancária: https://ajuda.kiwify.com.br/pt-br/article/como-alterar-a-minha-conta-bancaria-fophzq/

## Situação em 17/12/2026

- Produtos criados: 30 Dias de Posts Prontos (R$ 17), Nível 2 (R$ 67) e IA para Pequenos Negócios em 10 Passos (R$ 37).
- Checkout do ebook: https://pay.kiwify.com.br/UasO1Y3 (já no botão da página de vendas, com `?coupon=LANCAMENTO27` até 23/12 23:59).
- Cupom LANCAMENTO27: 27%, de 16/12/2026 00:00 a 23/12/2026 23:59.
- Desconto automático do Nível 2 para quem comprou o ebook: 30%, código CLIENTE10PASSOS30.
- Página de vendas: https://project-deployment-ceb161.netlify.app
- Pendente (feito à mão): anexar as 3 capas e os 5 materiais, apagar os módulos de exemplo da Kiwify ("Configurando as Aulas" e "Organizando o Conteúdo") nas 3 áreas de membros, conferir onde fica o e-mail de suporte, compra de teste.
