---
name: seo-local-sites
description: >
  Cria sites estáticos em HTML/CSS puro para negócios locais (encanador,
  clínica, restaurante, salão, advogado, dentista, prestador de serviço
  local etc.) otimizados para ranquear tanto na busca orgânica do Google
  quanto no Google Maps/Google Meu Negócio, prontos para hospedagem na
  Hostinger via FTP/hPanel. Use esta skill sempre que o usuário pedir para
  criar, gerar ou construir um site, site institucional, landing page ou
  página para uma empresa/negócio local, especialmente quando mencionar
  SEO local, ranquear no Google, aparecer no Google Maps, ou quando citar
  cidade/bairro + tipo de negócio (ex: "site para minha clínica em
  Pinheiros", "preciso de um site pro meu negócio ranquear no Google
  local"). Também aciona para pedidos de gerar/ajustar dados estruturados
  LocalBusiness (JSON-LD), meta tags locais, página de contato com mapa do
  Google, sitemap.xml, robots.txt, ou checklist de deploy para Hostinger —
  mesmo que o usuário não diga explicitamente "SEO local" ou "skill".
---

# SEO Local Sites — Sites Estáticos para Negócios Locais

Gera sites estáticos (HTML/CSS, sem framework/backend) para negócios locais,
construídos desde a primeira linha de código para ranquear bem tanto na
busca orgânica do Google quanto no Google Maps (o chamado "local pack"). A
diferença entre um site institucional genérico e um site que ranqueia
localmente está inteiramente em detalhes on-page: consistência de NAP,
dados estruturados corretos, menção real ao lugar onde o negócio atua, e
performance — não em design bonito. Esta skill garante que nenhum desses
detalhes seja esquecido, porque o Google local depende deles mais do que de
qualquer outro fator on-page.

---

## Passo 1 — Coletar informações do negócio

Antes de gerar qualquer HTML, colete (pergunte ao usuário o que faltar —
não invente NAP, é o dado mais sensível de todo o site):

| Campo | Exemplo | Obrigatório |
|---|---|---|
| **Nome exato do negócio** | "Clínica Odonto Vida" | Sim |
| **Endereço completo** | Rua, número, bairro, cidade, estado, CEP | Sim |
| **Telefone** (formato único a ser usado em todo o site) | (11) 91234-5678 | Sim |
| **Cidade e bairro principal** (foco do SEO local) | Pinheiros, São Paulo | Sim |
| **Área de atendimento** (se atende região além do endereço) | "Pinheiros, Vila Madalena, Itaim Bibi" | Se aplicável |
| **Tipo de negócio / schema mais específico** | Dentist, Plumber, Restaurant... | Sim (ver tabela abaixo) |
| **Serviço/especialidade principal** | "clareamento dental", "desentupimento" | Sim |
| **Horário de funcionamento** | Seg-Sex 9h-18h, Sáb 9h-13h | Sim |
| **Faixa de preço** | `$`, `$$`, `$$$`/`$$$$`, ou faixa numérica ("80-300") | Sim |
| **Latitude/longitude** | Pegue no Google Maps (botão direito > "O que há aqui") | Sim |
| **E-mail, redes sociais, WhatsApp** | — | Opcional |
| **Diferenciais / prova social** | anos de mercado, avaliações, certificações | Recomendado |
| **Domínio e se já está apontado na Hostinger** | — | Para o deploy |

Se o usuário pedir "faz um site pro meu negócio" sem esses dados, pergunte
antes de gerar — um site com NAP inventado ou incompleto é pior do que não
ter site, porque cria inconsistência que prejudica o ranqueamento.

---

## Passo 2 — Estrutura de páginas

Site estático multi-página (sem framework). Estrutura mínima recomendada:

```
/index.html          → Home (âncora do SEO local)
/servicos.html        → Serviços (ou uma página por serviço, se o negócio
                         tiver poucos serviços bem definidos e alto volume
                         de busca por cada um)
/sobre.html            → Sobre / História
/contato.html          → Contato (mapa incorporado — ver Passo 6)
/sitemap.xml
/robots.txt
/assets/               → CSS, imagens, favicon
```

Todas as páginas compartilham o mesmo `<header>` (navegação) e `<footer>`
(NAP) — gere esses blocos uma vez e reutilize literalmente, sem alterar uma
vírgula entre páginas.

Se o usuário pedir explicitamente um site menor (ex: só home + contato), a
estrutura acima é o ideal, não uma obrigação rígida — adapte o `<nav>` do
header para linkar somente as páginas que realmente existirão. Nunca deixe
no ar um link para `servicos.html` ou `sobre.html` se esses arquivos não
forem gerados; um link quebrado no menu é pior para SEO e experiência do
que um menu mais enxuto.

---

## Regra 1 — Consistência de NAP (Nome, Endereço, Telefone)

O Google cruza o NAP do site com o do Google Meu Negócio e com citações em
outros diretórios. Qualquer divergência (telefone com/sem DDD, "Av." vs
"Avenida", número do endereço diferente) sinaliza inconsistência e enfraquece
o ranqueamento local — por isso o NAP precisa ser **byte a byte idêntico**
em toda página do site.

- Defina o NAP **uma única vez** (ideal: como uma constante/bloco reutilizado
  ao montar o `<footer>`) e copie o mesmo bloco em todas as páginas.
- Coloque sempre no `<footer>`, dentro de uma tag semântica de endereço:
  ```html
  <footer>
    <address>
      <strong>{{BUSINESS_NAME}}</strong><br>
      {{STREET_ADDRESS}}, {{NEIGHBORHOOD}} — {{CITY}}/{{STATE}}, {{ZIP}}<br>
      Tel: <a href="tel:+55{{PHONE_DIGITS}}">{{PHONE_DISPLAY}}</a>
    </address>
  </footer>
  ```
- Use exatamente a mesma formatação de telefone (com ou sem espaço/traço) em
  todo lugar que ele aparecer — footer, JSON-LD, página de contato, links
  `tel:`.
- Se o negócio tiver perfil no Google Meu Negócio, o NAP do site deve bater
  100% com o que está lá — pergunte ao usuário se não tiver certeza, em vez
  de assumir uma variação "equivalente".

---

## Regra 2 — Meta tags com foco local

Toda página (principalmente a home) precisa de `title` e `meta description`
que mencionem **serviço + cidade/bairro** — é isso que aparece no snippet de
busca e é um dos sinais mais diretos de relevância local.

```html
<title>{{SERVIÇO_PRINCIPAL}} em {{BAIRRO}}, {{CIDADE}} | {{NOME_DO_NEGÓCIO}}</title>
<meta name="description" content="{{NOME_DO_NEGÓCIO}} oferece {{SERVIÇO_PRINCIPAL}} em {{BAIRRO}}, {{CIDADE}}. {{DIFERENCIAL_CURTO}}. Atendimento {{HORÁRIO_RESUMIDO}}. Ligue: {{TELEFONE}}.">
<link rel="canonical" href="https://{{DOMÍNIO}}/">
<meta property="og:title" content="{{SERVIÇO_PRINCIPAL}} em {{BAIRRO}}, {{CIDADE}} | {{NOME_DO_NEGÓCIO}}">
<meta property="og:description" content="{{DESCRIÇÃO_CURTA_LOCAL}}">
<meta property="og:type" content="business.business">
<meta property="og:locale" content="pt_BR">
```

Regras:
- `title` com no máximo ~60 caracteres (evita corte no Google).
- `description` com ~150–160 caracteres.
- Cada página interna (serviços, sobre, contato) tem seu próprio
  title/description únicos — nunca copie o da home — mas todos continuam
  mencionando cidade/bairro.
- Nunca empilhe a mesma cidade repetidas vezes de forma forçada
  ("keyword stuffing") — uma menção natural por tag é suficiente.

---

## Regra 3 — Dados estruturados JSON-LD (LocalBusiness)

Todo site precisa de um bloco `<script type="application/ld+json">` no
`<head>` da home (idealmente replicado, com `url` ajustada, nas demais
páginas) usando o **subtipo mais específico** de `LocalBusiness` — não o
genérico, quando existir um mais preciso, porque o Google usa o tipo para
decidir em quais features de busca o negócio pode aparecer (ex: menu para
restaurante, especialidades para médico).

| Tipo de negócio | Schema.org type |
|---|---|
| Restaurante / bar | `Restaurant` |
| Dentista | `Dentist` |
| Médico / clínica | `MedicalBusiness` ou `Physician` |
| Advogado | `Attorney` (ou `LegalService`) |
| Encanador | `Plumber` |
| Eletricista | `Electrician` |
| Salão de beleza | `HairSalon` ou `BeautySalon` |
| Academia | `ExerciseGym` |
| Loja física | `Store` |
| Escritório de contabilidade | `AccountingService` |
| Não há subtipo específico | `LocalBusiness` (genérico, último recurso) |

Campos obrigatórios no JSON-LD (todos vêm do NAP + dados coletados no Passo 1):

```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "@id": "https://{{DOMÍNIO}}/#localbusiness",
  "name": "{{NOME_DO_NEGÓCIO}}",
  "image": "https://{{DOMÍNIO}}/assets/fachada.jpg",
  "url": "https://{{DOMÍNIO}}/",
  "telephone": "+55{{TELEFONE_DIGITOS}}",
  "priceRange": "{{FAIXA_DE_PREÇO}}",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "{{ENDEREÇO_RUA_NÚMERO}}",
    "addressLocality": "{{CIDADE}}",
    "addressRegion": "{{ESTADO_SIGLA}}",
    "postalCode": "{{CEP}}",
    "addressCountry": "BR"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": {{LATITUDE}},
    "longitude": {{LONGITUDE}}
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "18:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Saturday"],
      "opens": "09:00",
      "closes": "13:00"
    }
  ],
  "areaServed": [
    {"@type": "City", "name": "{{CIDADE}}"},
    {"@type": "Place", "name": "{{BAIRRO_1}}"},
    {"@type": "Place", "name": "{{BAIRRO_2}}"}
  ]
}
```

Notas:
- `dayOfWeek` aceita array — não repita blocos para cada dia individual se
  o horário for igual.
- `latitude`/`longitude` são números, sem aspas.
- `priceRange` no JSON-LD precisa seguir a sintaxe que o schema.org/Google
  reconhece: `$`, `$$`, `$$$`, `$$$$`, ou uma faixa numérica como `"80-300"`.
  Texto livre como `"a partir de R$120"` não é um valor válido do campo e
  pode falhar na validação — se o usuário só te der um texto assim, converta
  para a faixa numérica equivalente (ex: "a partir de R$120 a visita" →
  `"120-300"`, ajustando ao contexto) e use o texto livre apenas no conteúdo
  visível da página, nunca dentro do JSON-LD.
- Se o negócio tiver avaliações reais confirmadas pelo usuário, é válido
  adicionar `aggregateRating` — mas **nunca invente números de review**;
  omita o campo se o usuário não fornecer dados reais.
- Valide mentalmente contra o [Rich Results Test do Google] antes de
  finalizar: todo campo obrigatório do tipo escolhido precisa estar
  presente (subtypes como `Restaurant` exigem `servesCuisine` se o usuário
  tiver essa info; não é obrigatório, mas melhora o resultado).

---

## Regra 4 — Menção natural de cidade/bairro no conteúdo

Dados estruturados sozinhos não bastam — o Google também lê o texto visível
da página para confirmar relevância local. Garanta:

- **H1** (único por página) menciona a cidade ou bairro de forma natural.
  Exemplo: `<h1>Encanador em Pinheiros, São Paulo</h1>` em vez de apenas
  `<h1>Nossos Serviços</h1>`.
- **Parágrafo de introdução** (logo após o H1) reforça a localização junto
  com o que o negócio faz — não é uma repetição robótica do H1, é uma frase
  que um cliente local realmente leria.
- **Pelo menos um H2** também menciona a cidade/bairro (ex: "Por que somos
  o encanador mais chamado em Pinheiros" ou "Atendemos toda a região de
  Pinheiros e Vila Madalena").
- Fora esses pontos obrigatórios, deixe o restante do texto natural — não
  force a cidade em toda frase. Menção excessiva soa como spam tanto para
  o leitor quanto para os algoritmos de qualidade do Google.

---

## Regra 5 — Página de Contato com mapa do Google incorporado

`contato.html` precisa ter um `<iframe>` do Google Maps apontando para o
endereço exato do NAP (não para uma busca genérica pela cidade).

```html
<section aria-labelledby="mapa-titulo">
  <h2 id="mapa-titulo">Nossa localização em {{BAIRRO}}, {{CIDADE}}</h2>
  <iframe
    src="https://www.google.com/maps/embed?pb=!1m18!1m12...COLE_O_EMBED_REAL_AQUI"
    width="100%" height="450" style="border:0;" allowfullscreen=""
    loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    title="Mapa de localização — {{NOME_DO_NEGÓCIO}}, {{BAIRRO}}, {{CIDADE}}">
  </iframe>
</section>
```

Como conseguir o embed real (explique isso ao usuário se ele não souber):
Google Maps → buscar o endereço exato → Compartilhar → Incorporar um mapa →
copiar o HTML do `<iframe>` e usar o `src` real ali. Nunca deixe um `src`
placeholder no arquivo final — sem o embed real o mapa não carrega.

Se você (Claude) estiver gerando o site sem acesso a navegador para extrair
esse embed manualmente (ex: rodando de forma autônoma, sem o usuário do
lado colando o código), não deixe o placeholder no arquivo — use o formato
de embed funcional baseado só no endereço, que não depende do fluxo
"Compartilhar":

```
https://www.google.com/maps?q={{ENDERECO_URL_ENCODED}}&output=embed
```

Monte `{{ENDERECO_URL_ENCODED}}` a partir do endereço completo do NAP
(rua, número, bairro, cidade, estado), devidamente URL-encoded. Esse
formato carrega um mapa real centrado no endereço, mesmo sem o código
`pb=...` do fluxo de incorporação manual. Se depois o usuário tiver acesso
ao painel do Google Maps, oriente a trocar pelo embed oficial — mas o site
nunca deve ser entregue com um `src` que não carrega.

Ao lado ou abaixo do mapa, repita o NAP em `<address>` (mesmo bloco do
footer) e, se o usuário quiser, um formulário de contato simples — mas o
mapa é o item obrigatório desta página.

---

## Regra 6 — HTML semântico e performance (Core Web Vitals)

Google usa performance e mobile-friendliness como fator de ranqueamento
direto, e um site lento ou mal estruturado carrega mal em conexões móveis
— exatamente o dispositivo que a maioria das buscas locais usa. Ao gerar
cada página:

- **Um único `<h1>` por página.** Nunca zero, nunca mais de um.
- **Tags semânticas de verdade**, não `<div>` genérica para tudo:
  `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`,
  `<address>`.
- **Todo `<img>` tem `alt` descritivo** (descreve a imagem para quem usa
  leitor de tela — não apenas "imagem" ou o nome do arquivo). Quando fizer
  sentido, inclua o serviço/local no alt (ex:
  `alt="Fachada da Clínica Odonto Vida em Pinheiros, São Paulo"`).
- **`loading="lazy"`** em toda imagem abaixo da dobra (primeira imagem
  visível no viewport pode ficar sem lazy, para não atrasar o LCP).
- **CSS em um único arquivo externo** (`assets/style.css`), sem inline
  excessivo — evita bloqueio de renderização e facilita cache no navegador.
- **Fontes do Google Fonts** (se usadas) com `rel="preconnect"` antes do
  link da fonte, para não atrasar o First Contentful Paint.
- **Sem frameworks/bibliotecas JS pesadas** — este é um site estático
  simples; JavaScript, se necessário, deve ser mínimo e no fim do `<body>`.
- **Imagens otimizadas**: recomende ao usuário formatos `.webp` e dimensões
  já redimensionadas para o uso real (não confiar em `width`/`height` CSS
  para encolher uma imagem gigante) — isso é o que mais pesa no Core Web
  Vitals (LCP) em sites de negócio local cheios de fotos.
- **`<meta name="viewport" content="width=device-width, initial-scale=1">`**
  em toda página — obrigatório para mobile-friendliness.

---

## Passo 6 — sitemap.xml e robots.txt

Gere os dois arquivos na raiz do site, listando **apenas as páginas que
você de fato gerou** neste site (se o escopo pedido pelo usuário for menor
que a estrutura completa do Passo 2, o sitemap reflete só o que existe —
nunca liste uma URL cujo arquivo não foi criado):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://{{DOMÍNIO}}/</loc><priority>1.0</priority></url>
  <url><loc>https://{{DOMÍNIO}}/servicos.html</loc><priority>0.8</priority></url>
  <url><loc>https://{{DOMÍNIO}}/sobre.html</loc><priority>0.6</priority></url>
  <url><loc>https://{{DOMÍNIO}}/contato.html</loc><priority>0.8</priority></url>
</urlset>
```

```
User-agent: *
Allow: /

Sitemap: https://{{DOMÍNIO}}/sitemap.xml
```

---

## Gerando o template de exemplo (`index.html`)

Quando o usuário pedir um template, um exemplo, ou disser "gera o index.html
já aplicando isso", use `assets/index-example.html` como base. Ele já
implementa todas as regras acima (NAP no footer, meta tags locais, JSON-LD
completo com `Dentist` como exemplo de subtipo, H1/intro/H2 com
cidade/bairro, HTML semântico, lazy loading, preconnect de fontes). Copie o
arquivo, substitua todos os placeholders `{{ASSIM}}` pelos dados reais do
negócio coletados no Passo 1, e ajuste o `@type` do JSON-LD para o subtipo
correto da tabela da Regra 3. Não deixe nenhum `{{PLACEHOLDER}}` no arquivo
final entregue ao usuário — isso quebra o schema e vaza para o conteúdo
visível.

Para as demais páginas (`servicos.html`, `sobre.html`, `contato.html`),
reaproveite o mesmo `<head>` (ajustando title/description por página, Regra
2) e o mesmo header/footer do exemplo — apenas o `<main>` muda. A página de
contato precisa adicionalmente do bloco de mapa da Regra 5.

---

## Checklist final antes do deploy (Hostinger — FTP/hPanel)

Antes de considerar o site pronto para subir, percorra este checklist com
o usuário e confirme cada item — não pule etapas mesmo que o site "pareça"
pronto:

- [ ] **NAP idêntico** em todas as páginas (nome, endereço e telefone
      formatados exatamente igual em cada footer/contato)
- [ ] **JSON-LD `LocalBusiness`/subtipo** presente e válido em todas as
      páginas, sem placeholders esquecidos
- [ ] **Cidade/bairro mencionados** no H1, na introdução e em pelo menos um
      H2 de cada página relevante
- [ ] **Mapa do Google incorporado** na página de Contato, com `src` real
      (não placeholder)
- [ ] **Site rápido e mobile-friendly**: imagens otimizadas/`.webp`,
      `loading="lazy"` aplicado, CSS externo, sem JS pesado, viewport meta
      presente
- [ ] **`sitemap.xml` e `robots.txt`** atualizados na raiz, refletindo só
      as páginas reais do site

Só depois disso, oriente o deploy:

1. **Via hPanel (mais simples):** hPanel → Websites → Gerenciar → Gerenciador
   de Arquivos → entrar em `public_html` (ou subpasta do domínio) → fazer
   upload de todos os arquivos/pastas do site.
2. **Via FTP:** hPanel → Contas FTP (criar uma se não existir) → conectar
   com um cliente FTP (ex: FileZilla) usando host, usuário e senha da
   Hostinger → enviar os arquivos para `public_html`.
3. Depois do upload, testar o site no domínio real, verificar se o mapa
   carrega, testar em um celular real, e submeter o `sitemap.xml` no Google
   Search Console.

---

## Princípios gerais

1. **NAP é sagrado** — nunca varie a formatação entre páginas, e nunca
   invente dados que o usuário não confirmou.
2. **Local não é decoração** — cidade/bairro precisam aparecer em lugares
   que o Google realmente lê (title, H1, JSON-LD), não só "em algum lugar
   do texto".
3. **HTML puro e leve** — sem frameworks, sem dependências desnecessárias;
   isso é o que garante velocidade em conexões móveis.
4. **Nada de placeholder no entregável final** — todo `{{ASSIM}}` precisa
   virar dado real antes de entregar o arquivo ao usuário.
5. **O checklist de deploy não é opcional** — é a última linha de defesa
   contra um site que "parece pronto" mas não vai ranquear.
