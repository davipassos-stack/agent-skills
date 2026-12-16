# Como colocar a página de vendas no ar (Netlify, grátis)

Conferido na documentação oficial da Netlify em 16/12/2026.

## Antes
- [ ] Ter o link de checkout da Kiwify colado na página (`CHECKOUT_URL` no `index.html`). Dá para publicar antes e atualizar depois, mas os botões só funcionam com o link.

## Publicar
1. [ ] Descompactar `pagina-de-vendas.zip` numa pasta. Dentro dela devem estar `index.html`, `privacidade.html`, `estilo.css` e a pasta `assets`.
2. [ ] Criar conta grátis em netlify.com (pode entrar com a conta Google). **Faça isso antes de publicar:** site publicado sem conta é temporário e some se não for reivindicado em cerca de 1 hora.
3. [ ] Já logado, abrir app.netlify.com/drop.
4. [ ] Arrastar **a pasta** (não o ZIP) para a área indicada e esperar o upload.
5. [ ] A Netlify mostra um endereço aleatório terminado em `.netlify.app`. Abrir e conferir no computador e no celular, incluindo o link da política de privacidade no rodapé.
6. [ ] Trocar o nome: nas configurações do projeto, mudar o nome para algo como `ia-pequenos-negocios`. O endereço vira `ia-pequenos-negocios.netlify.app` (se o nome estiver livre).

## Depois
- [ ] Kiwify: colocar o endereço no campo "Site" dos 3 produtos.
- [ ] Script do desafio: trocar `LINK_PRIVACIDADE` por `https://SEU-ENDERECO.netlify.app/privacidade.html` e, no formulário já criado, atualizar o link na descrição.
- [ ] Para atualizar a página (ex.: link de checkout ou cupom), abrir o projeto na Netlify, ir em **Deploys** e arrastar a pasta nova para a área de upload. O endereço continua o mesmo.

## Fontes
- Netlify Drop Quickstart: https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/
- Get started with Netlify CLI (prazo de 1 hora para reivindicar deploys anônimos): https://docs.netlify.com/api-and-cli-guides/cli-guides/get-started-with-cli/
- Understand domains (nome do projeto define o endereço .netlify.app): https://docs.netlify.com/manage/domains/domains-fundamentals/understand-domains/
