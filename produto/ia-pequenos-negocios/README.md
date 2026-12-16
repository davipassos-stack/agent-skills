# Ebook "IA para Pequenos Negócios"

- `manuscrito/` — texto em Markdown (edite aqui)
- `build/` — estilo (CSS) e script de geração
- `fontes-tipograficas/` — Inter e Sora (SIL OFL, gratuitas, uso comercial permitido)
- `dist/IA-para-Pequenos-Negocios.pdf` — PDF pronto (A5, 52 páginas)

Gerar o PDF (precisa de pandoc, pdfunite e Playwright):

```
AUTOR="Seu Nome" node build/build.mjs
```
