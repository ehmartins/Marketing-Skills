# 7P e JF Terraplenagem — Site

Site estático (HTML + CSS puro, sem framework) para a 7P e JF Terraplenagem,
gerado a partir da análise do arquivo enviado
(`79f04031-geminicode1785795563473.html`) e reconstruído seguindo as regras
de SEO local da skill `seo-local-sites` deste repositório.

## O que mudou em relação ao arquivo original

- **Multi-página**: o conteúdo de uma única `index.html` foi dividido em
  `index.html`, `servicos.html`, `sobre.html` e `contato.html`, cada uma com
  `title`/`description` próprios — melhora a indexação e permite cada página
  ranquear por intenções de busca diferentes.
- **Sem Tailwind via CDN**: o script `cdn.tailwindcss.com` (build em tempo de
  execução no navegador) foi substituído por um único `assets/style.css`
  estático. Isso elimina JS de bloqueio de renderização e é a mudança de
  performance mais significativa (Tailwind Play CDN é oficialmente
  desaconselhado para produção).
- **Conteúdo de Terraplenagem**: o arquivo original citava "terraplenagem" só
  no título/H1, sem nenhuma seção sobre o serviço. Foi adicionada a seção
  "Terraplenagem e Movimentação de Terra" (`servicos.html#terraplenagem`) com
  escavação/nivelamento, fornecimento de solo/aterro, compactação e locação de
  caminhões — alinha o conteúdo ao que o nome/título da empresa promete.
- **Dados estruturados (JSON-LD)**: adicionado `LocalBusiness` completo (NAP,
  geo, áreas atendidas) na home e `FAQPage` na página de Contato, espelhando
  exatamente as perguntas visíveis.
- **Acessibilidade**: link "Pular para o conteúdo", `aria-current="page"` no
  menu, `alt` mais descritivo com local nas imagens, ícones decorativos com
  `aria-hidden`.
- **`sitemap.xml` e `robots.txt`** adicionados na raiz.

## ⚠️ Placeholders que PRECISAM ser confirmados/substituídos antes do deploy

O arquivo original já continha estes itens como placeholder — foram mantidos
idênticos para não inventar dado novo, mas **não publique o site sem
resolvê-los**:

- [ ] **Telefone/WhatsApp**: `(11) 99999-9999` / `5511999999999` em todas as
      páginas (header, hero, footer, botão flutuante, `tel:`/`wa.me`, e no
      JSON-LD `telephone`) é um número de exemplo. Substitua pelo número real
      em **todos os lugares** — é NAP, precisa ser idêntico em todo o site.
- [ ] **Imagens**: as páginas referenciam `assets/img/logo.webp`,
      `assets/img/hero-bg.webp`, `assets/img/sobre-licenca.webp`,
      `assets/img/servicos-residuos.webp` e `assets/img/favicon.png` — nenhum
      desses arquivos existe ainda (a pasta `assets/img/` foi criada vazia).
      Envie fotos reais da base/frota/documentação nesses nomes, já em
      `.webp` e redimensionadas para o tamanho de uso real.
- [ ] **Horário de funcionamento**: não foi confirmado no material original,
      por isso o JSON-LD não inclui `openingHoursSpecification` (Google
      recomenda o campo, mas é melhor omiti-lo do que inventar horário).
      Assim que o cliente confirmar, adicione o bloco em `index.html`
      (ver exemplo em `../seo-local-sites/assets/index-example.html`).
- [ ] **`priceRange`**: não incluído no JSON-LD por não haver faixa de preço
      confirmada (serviço é cotado por volume/tipo de resíduo). Se o cliente
      quiser divulgar uma faixa, adicione depois.
- [ ] **Domínio**: todas as tags `canonical`/`og:url`/JSON-LD usam
      `https://www.7pejfterraplenagem.com.br/`, igual ao arquivo original.
      Confirme que é o domínio definitivo antes de publicar.

## Checklist de deploy (Hostinger — FTP/hPanel)

- [ ] NAP idêntico nas 4 páginas (nome, endereço, telefone) — já está, só
      falta trocar o telefone placeholder acima.
- [ ] JSON-LD `LocalBusiness` (home) e `FAQPage` (contato) validados no
      [Rich Results Test do Google](https://search.google.com/test/rich-results).
- [ ] Imagens reais no lugar dos placeholders em `assets/img/`.
- [ ] Testar em celular real (menu mobile, botão flutuante do WhatsApp, mapa).
- [ ] Upload via hPanel (Gerenciador de Arquivos → `public_html`) ou FTP.
- [ ] Submeter `sitemap.xml` no Google Search Console.

## Estrutura

```
7p-e-jf-terraplenagem/
├── index.html
├── servicos.html
├── sobre.html
├── contato.html
├── sitemap.xml
├── robots.txt
└── assets/
    ├── style.css
    ├── main.js
    └── img/        ← adicionar aqui as imagens reais (ver placeholders acima)
```
