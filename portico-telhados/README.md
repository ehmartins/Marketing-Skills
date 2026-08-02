# Site Pórtico Telhados — Zona Sul SP

Site institucional estático (HTML/CSS/JS puro, sem build/framework) para a Pórtico Telhados,
com foco em SEO local para a Zona Sul de São Paulo: uma Home institucional + uma subpágina de
"Reforma de Telhados" para cada bairro atendido.

## Estrutura

```
portico-telhados/
├── index.html                                → redireciona "/" para a Home
├── empresa-de-telhados-zona-sul-sp/index.html → Home (Página 1 do briefing)
├── reforma-de-telhados-brooklin-sp/index.html → Página modelo (Página 2 do briefing)
├── reforma-de-telhados-<bairro>-sp/index.html → 1 página por bairro (gerada)
├── areas-atendidas/index.html                 → hub com links para todos os bairros
├── assets/css/style.css                       → estilos (paleta, grid, responsivo)
├── assets/js/main.js                          → menu mobile
├── data/bairros.json                          → fonte de dados dos bairros
├── generate.py                                → gera todas as páginas a partir do JSON
├── sitemap.xml / robots.txt                   → SEO técnico
```

Cada bairro vira uma pasta com `index.html` dentro (`/reforma-de-telhados-moema-sp/`), então o
site funciona com URLs limpas em **qualquer hospedagem estática** (Netlify, Vercel, GitHub Pages,
cPanel, S3...) sem precisar configurar rewrites — é só publicar a pasta `portico-telhados/` como
raiz do domínio.

## Como adicionar/remover bairros

1. Edite `data/bairros.json` — adicione `{ "slug": "...", "nome": "...", "preposicao": "em|no|na" }`.
2. Rode `python3 generate.py`.
3. O script cria/atualiza automaticamente: a página do bairro, os links internos (Home, hub de
   Áreas Atendidas, páginas de bairros vizinhos), o `sitemap.xml` e o `robots.txt`.

Não edite as páginas geradas (dentro de `reforma-de-telhados-*-sp/`) diretamente — as mudanças
serão perdidas na próxima execução. Para mudar o texto/estrutura, edite os templates dentro de
`generate.py` (funções `build_home`, `build_bairro_page`, `build_areas_hub`).

Bairros incluídos por padrão (lista sugerida dos mais buscados na Zona Sul — ajuste conforme sua
prioridade real de negócio): Brooklin, Vila Mariana, Moema, Campo Belo, Itaim Bibi, Chácara Klabin,
Saúde, Cursino, Jabaquara, Santo Amaro, Campo Grande, Interlagos, Cidade Ademar, Socorro, Grajaú,
Cidade Dutra, Capela do Socorro, Vila Andrade, Real Parque, Morumbi, Ibirapuera.

## Antes de publicar (pendências)

- **Domínio**: todas as tags `canonical`/`og:url`/`sitemap.xml` usam o placeholder
  `https://www.porticotelhados.com.br`. Troque o valor de `"dominio"` em `data/bairros.json` pelo
  domínio real e rode `generate.py` de novo.
- **Logo e fotos**: os espaços marcados "inserir imagem real" em `assets/img/` e no HTML são
  placeholders. Troque pela logo e fotos reais de obras.
- **Google Meu Negócio / endereço**: o schema.org (`RoofingContractor`) não inclui endereço de rua
  porque não foi informado. Se a empresa tiver endereço fixo/comercial, adicione em
  `local_business_schema()` (função `head`) em `generate.py` — isso ajuda bastante o ranqueamento
  local (Google Maps / Perfil da Empresa).
- **WhatsApp**: os botões usam o número de Atendimento `(11) 97642-7473` via link `wa.me` com
  mensagem pré-preenchida. Os números de Obras e Financeiro aparecem só no rodapé, como no
  briefing.

## Rodar localmente

```bash
python3 -m http.server 8000
# depois abra http://localhost:8000/
```

## SEO técnico já incluso

- Meta title/description otimizados por página (title únicos, sem duplicidade entre bairros).
- `rel=canonical` em todas as páginas.
- Open Graph básico (og:title, og:description, og:url, og:locale).
- JSON-LD `RoofingContractor` (schema.org) em todas as páginas, com `areaServed` listando os
  bairros — ajuda o Google a entender a área de cobertura geográfica do negócio.
- H1 único por página com a palavra-chave geográfica nas primeiras palavras, como pedido no
  briefing.
- Interlinking: toda página de bairro linka para a Home, para o hub de Áreas Atendidas e para
  bairros vizinhos (distribui autoridade entre as páginas — importante para ranquear em vários
  bairros ao mesmo tempo).
- `sitemap.xml` e `robots.txt` prontos (lembrar de submeter o sitemap no Google Search Console
  após publicar).
- Rodapé com NAP (Nome, Endereço, Telefone) idêntico em todas as páginas, como pedido no briefing
  — consistência de NAP é um fator relevante para SEO local.
