#!/usr/bin/env python3
"""Gera o site estático da Pórtico Telhados.

Lê data/bairros.json e produz:
  - / (redirect para a home)
  - /empresa-de-telhados-zona-sul-sp/   (Home)
  - /reforma-de-telhados-<slug>-sp/     (uma página por bairro, incl. Brooklin)
  - /areas-atendidas/                   (hub com links para todos os bairros)
  - sitemap.xml / robots.txt

Reexecute após editar data/bairros.json para adicionar/remover bairros:
    python3 generate.py
"""
import json
import os
import unicodedata

ROOT = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(ROOT, "data", "bairros.json"), encoding="utf-8") as f:
    DATA = json.load(f)

DOMINIO = DATA["dominio"]
PRINCIPAL = DATA["bairro_principal"]
BAIRROS = [PRINCIPAL] + DATA["bairros"]

TEL_ATENDIMENTO = "5511976427473"
TEL_OBRAS = "5511976534803"
TEL_FINANCEIRO = "5511976535512"
EMAIL_1 = "siqueira.danielambs@gmail.com"
EMAIL_2 = "afrancarusso62@gmail.com"
CNPJ = "13.054.789/0001-05"

NAV_LINKS = [
    ("Home", "/empresa-de-telhados-zona-sul-sp/"),
    ("Reforma de Telhados", "/reforma-de-telhados-brooklin-sp/"),
    ("Áreas Atendidas", "/areas-atendidas/"),
    ("Diferenciais", "/empresa-de-telhados-zona-sul-sp/#diferenciais"),
]


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return text.lower().replace(" ", "-")


def wa_link(numero, mensagem):
    from urllib.parse import quote

    return f"https://wa.me/{numero}?text={quote(mensagem)}"


def head(title, description, canonical_path, schema_json):
    canonical = f"{DOMINIO}{canonical_path}"
    return f"""<meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index, follow">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Pórtico Telhados">
  <link rel="stylesheet" href="/assets/css/style.css">
  <script type="application/ld+json">
{schema_json}
  </script>"""


def local_business_schema(area_served_names, page_url, extra_service=None):
    schema = {
        "@context": "https://schema.org",
        "@type": "RoofingContractor",
        "name": "Pórtico Telhados",
        "url": page_url,
        "telephone": "+55 11 97642-7473",
        "email": EMAIL_1,
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "São Paulo",
            "addressRegion": "SP",
            "addressCountry": "BR",
        },
        "areaServed": [{"@type": "Place", "name": n} for n in area_served_names],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
            ],
            "opens": "08:00",
            "closes": "18:00",
        },
        "sameAs": [],
    }
    if extra_service:
        schema["makesOffer"] = {
            "@type": "Offer",
            "itemOffered": {
                "@type": "Service",
                "name": extra_service,
                "areaServed": area_served_names[0],
            },
        }
    return json.dumps(schema, ensure_ascii=False, indent=2)


def header_html(active_path=""):
    nav_items = "\n        ".join(
        f'<li><a href="{href}">{label}</a></li>' for label, href in NAV_LINKS
    )
    return f"""<header class="site-header">
    <div class="container header-inner">
      <a href="/empresa-de-telhados-zona-sul-sp/" class="logo">
        <span class="logo-mark">PT</span>
        Pórtico Telhados
      </a>
      <nav class="main-nav" id="main-nav">
        <ul>
        {nav_items}
        </ul>
        <a class="btn btn-primary" href="{wa_link(TEL_ATENDIMENTO, 'Olá! Vim do site da Pórtico Telhados e gostaria de um orçamento.')}" target="_blank" rel="noopener">Falar no WhatsApp</a>
      </nav>
      <button class="nav-toggle" id="nav-toggle" aria-label="Abrir menu" aria-expanded="false">&#9776;</button>
    </div>
  </header>"""


def footer_html():
    return f"""<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <h5>Pórtico Telhados - Soluções Completas e Seguras</h5>
          <p>CNPJ: {CNPJ}</p>
          <p>Área de Atendimento: Zona Sul de São Paulo, SP (Brooklin, Vila Mariana e região).</p>
          <p>Horário de Atendimento: Segunda a Sexta, das 08:00 às 18:00.</p>
        </div>
        <div>
          <h5>Contatos</h5>
          <ul>
            <li>&#128222; (11) 97642-7473 (Atendimento)</li>
            <li>&#128222; (11) 97653-4803 (Obras - Luiz)</li>
            <li>&#128222; (11) 97653-5512 (Financeiro)</li>
            <li>&#9993; {EMAIL_1}</li>
            <li>&#9993; {EMAIL_2}</li>
          </ul>
        </div>
        <div>
          <h5>Áreas Atendidas</h5>
          <ul>
            <li><a href="/areas-atendidas/">Ver todos os bairros da Zona Sul</a></li>
            <li><a href="/reforma-de-telhados-brooklin-sp/">Brooklin</a></li>
            <li><a href="/reforma-de-telhados-vila-mariana-sp/">Vila Mariana</a></li>
            <li><a href="/reforma-de-telhados-santo-amaro-sp/">Santo Amaro</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        &copy; {DOMINIO.split("//")[1]} — Pórtico Telhados. Todos os direitos reservados.
      </div>
    </div>
  </footer>
  <a class="whatsapp-float" href="{wa_link(TEL_ATENDIMENTO, 'Olá! Vim do site da Pórtico Telhados e gostaria de um orçamento.')}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">&#128172;</a>
  <script src="/assets/js/main.js"></script>"""


def page_shell(head_content, body_content, active_path=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  {head_content}
</head>
<body>
  {header_html(active_path)}
  {body_content}
  {footer_html()}
</body>
</html>
"""


def write_page(rel_dir, html):
    out_dir = os.path.join(ROOT, rel_dir) if rel_dir else ROOT
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


# --------------------------------------------------------------------------
# ROOT REDIRECT (/  ->  /empresa-de-telhados-zona-sul-sp/)
# --------------------------------------------------------------------------
def build_root_redirect():
    target = "/empresa-de-telhados-zona-sul-sp/"
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url={target}">
  <link rel="canonical" href="{DOMINIO}{target}">
  <title>Pórtico Telhados | Empresa de Telhados na Zona Sul de SP</title>
  <script>window.location.replace("{target}");</script>
</head>
<body>
  <p>Redirecionando para <a href="{target}">{DOMINIO}{target}</a>...</p>
</body>
</html>
"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


# --------------------------------------------------------------------------
# HOME PAGE — /empresa-de-telhados-zona-sul-sp/
# --------------------------------------------------------------------------
def build_home():
    path = "/empresa-de-telhados-zona-sul-sp/"
    title = "Empresa de Telhados na Zona Sul SP | Pórtico Telhados"
    description = (
        "Construção e reforma de telhados no Brooklin e Zona Sul de SP. "
        "Estruturas metálicas e madeira. Garantia de 5 anos. Solicite um orçamento em 1h!"
    )
    schema = local_business_schema(
        [b["nome"] for b in BAIRROS] + ["Zona Sul de São Paulo"],
        f"{DOMINIO}{path}",
        extra_service="Construção e Reforma de Telhados",
    )
    wa_orcamento = wa_link(
        TEL_ATENDIMENTO,
        "Olá! Quero um orçamento de telhado. Segue o endereço e a metragem aproximada:",
    )

    areas_links = "\n            ".join(
        f'<a href="/reforma-de-telhados-{b["slug"]}-sp/">{b["nome"]}</a>' for b in BAIRROS[:8]
    )

    body = f"""<main>
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <p class="breadcrumb">Início</p>
          <h1>Empresa de Telhados na Zona Sul de SP: Construção e Reforma com Alto Padrão</h1>
          <p class="lead">
            Procurando uma <strong>empresa de telhados na Zona Sul de SP</strong> que entregue segurança,
            cumprimento rigoroso de prazos e excelência técnica? A Pórtico Telhados é especialista na
            construção, reforma estrutural e troca de coberturas (acima de 60m²) para condomínios,
            prédios, comércios e residências de alto padrão. Com mais de 40 anos de experiência
            acumulada no setor, protegemos o seu patrimônio com engenharia de ponta e materiais de
            primeira linha.
          </p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="{wa_orcamento}" target="_blank" rel="noopener">Falar com um Engenheiro no WhatsApp</a>
            <a class="btn btn-outline" href="mailto:{EMAIL_1}?subject=Solicitação de orçamento - Telhado">Solicitar Orçamento por E-mail</a>
          </div>
          <div class="hero-badges">
            <span class="badge">+40 anos de experiência</span>
            <span class="badge">Garantia de 5 anos</span>
            <span class="badge">Orçamento em até 1h</span>
            <span class="badge">Equipe certificada NR-35</span>
          </div>
        </div>
        <div class="hero-media">Foto de obra da Pórtico Telhados<br>(inserir imagem real)</div>
      </div>
    </section>

    <section>
      <div class="container text-block">
        <div class="section-head left">
          <h2>Soluções Definitivas para Telhados Residenciais, Condomínios e Indústrias</h2>
        </div>
        <p>
          Sabemos que problemas estruturais ou reformas mal executadas geram prejuízos incalculáveis.
          É por isso que não fazemos apenas "reparos rápidos". Nosso foco é entregar obras robustas e
          duradouras. Trabalhamos com as melhores marcas do mercado (Brasilit, Eternit, Tégula, Gerdau)
          e cuidamos de tudo: do fornecimento de materiais à mão de obra altamente qualificada.
        </p>
        <div class="materials">
          <span>Brasilit</span><span>Eternit</span><span>Tégula</span><span>Gerdau</span>
        </div>

        <h3>O que entregamos para o seu projeto no Brooklin e região:</h3>
        <div class="cards">
          <div class="card">
            <h4>Construção de Telhados Novos</h4>
            <p>Projetos do zero com estruturas metálicas ou de madeira, garantindo total estabilidade.</p>
          </div>
          <div class="card">
            <h4>Reforma Estrutural (a partir de 60m²)</h4>
            <p>Modernização e adequação técnica de coberturas antigas para condomínios e galpões.</p>
          </div>
          <div class="card">
            <h4>Manta Térmica e Troca de Telhas</h4>
            <p>Conforto térmico e modernização com telhas cerâmicas, fibrocimento, termoacústicas (sanduíche) e muito mais.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="alt" id="diferenciais">
      <div class="container text-block">
        <div class="section-head left">
          <h2>Por que administradoras e construtoras escolhem a Pórtico Telhados?</h2>
        </div>
        <p>
          A Pórtico Telhados foi construída sobre dois pilares: experiência e confiança. Não entregamos
          apenas uma obra; entregamos tranquilidade e segurança jurídica e técnica para o seu condomínio
          ou empresa.
        </p>
        <h3>Nossos Diferenciais Exclusivos</h3>
        <div class="diff-grid">
          <div class="diff-item">
            <strong>Garantia Sólida</strong>
            <p>5 anos de garantia estrutural para o seu telhado e 2 anos para calhas e rufos instalados.</p>
          </div>
          <div class="diff-item">
            <strong>Segurança Total (NR-35)</strong>
            <p>Equipe própria, certificada para trabalho em altura e equipada com EPIs e ferramentas elétricas modernas.</p>
          </div>
          <div class="diff-item">
            <strong>Agilidade no Orçamento</strong>
            <p>Envie o endereço e metragem via WhatsApp e receba uma estimativa de custos em até 1 hora (via análise no Google Maps), seguida de visita técnica especializada.</p>
          </div>
          <div class="diff-item">
            <strong>Transparência Institucional</strong>
            <p>Emissão de Nota Fiscal, cronograma de obra respeitado e opções facilitadas de pagamento (Pix, Transferência e Boleto com parcelamento).</p>
          </div>
        </div>
      </div>
    </section>

    <section>
      <div class="container text-block">
        <div class="section-head left">
          <h2>Atendemos toda a Zona Sul de São Paulo</h2>
          <p>Além do Brooklin, nossa equipe atua nos principais bairros da região:</p>
        </div>
        <div class="areas-grid">
          {areas_links}
        </div>
        <p><a href="/areas-atendidas/">Ver lista completa de bairros atendidos →</a></p>
      </div>
    </section>

    <section class="alt">
      <div class="container">
        <div class="cta-band">
          <h2>Pare de adiar a segurança do seu patrimônio. Solicite seu orçamento hoje!</h2>
          <p>
            Sua obra precisa de profissionais de verdade. Seja no Brooklin, Vila Mariana ou qualquer
            bairro da Zona Sul, nossa equipe está pronta para avaliar o seu projeto com rapidez e precisão.
          </p>
          <div class="cta-actions">
            <a class="btn btn-primary" href="{wa_orcamento}" target="_blank" rel="noopener">Falar com um Engenheiro no WhatsApp</a>
            <a class="btn btn-outline" style="border-color:#fff;color:#fff" href="mailto:{EMAIL_1}?subject=Solicitação de orçamento - Telhado">Solicitar Orçamento por E-mail</a>
          </div>
        </div>
      </div>
    </section>
  </main>"""

    html = page_shell(head(title, description, path, schema), body)
    write_page("empresa-de-telhados-zona-sul-sp", html)


# --------------------------------------------------------------------------
# BAIRRO PAGES — /reforma-de-telhados-<slug>-sp/
# --------------------------------------------------------------------------
def build_bairro_page(bairro):
    slug = bairro["slug"]
    nome = bairro["nome"]
    prep = bairro["preposicao"]
    path = f"/reforma-de-telhados-{slug}-sp/"

    title = f"Reforma de Telhados {prep} {nome} SP | Pórtico Telhados"
    description = (
        f"Especialistas em construção e reforma de telhados para condomínios e empresas "
        f"{prep} {nome} e Zona Sul de SP. Estruturas em madeira e metal. Orçamento rápido!"
    )
    schema = local_business_schema(
        [nome, "Zona Sul de São Paulo"],
        f"{DOMINIO}{path}",
        extra_service=f"Reforma e Construção de Telhados {prep} {nome}",
    )
    wa_orcamento = wa_link(
        TEL_ATENDIMENTO,
        f"Olá! Quero um orçamento de telhado {prep} {nome}. Segue o endereço e a metragem aproximada:",
    )

    outros = [b for b in BAIRROS if b["slug"] != slug][:10]
    outros_links = "\n            ".join(
        f'<li><a href="/reforma-de-telhados-{b["slug"]}-sp/">{b["nome"]}</a></li>' for b in outros
    )

    body = f"""<main>
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <p class="breadcrumb"><a href="/empresa-de-telhados-zona-sul-sp/">Início</a> / Reforma de Telhados {prep} {nome}</p>
          <h1>Reforma de Telhados {prep} {nome} e Zona Sul: Segurança e Durabilidade</h1>
          <p class="lead">
            Seu condomínio ou comércio precisa de uma intervenção profissional na cobertura?
            A reforma de telhados {prep} {nome} e em toda a Zona Sul de São Paulo exige conhecimento
            técnico, engenharia de materiais e foco rigoroso em normas de segurança. A Pórtico Telhados
            executa substituições completas e construções de novos telhados com maestria.
          </p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="{wa_orcamento}" target="_blank" rel="noopener">Solicitar Avaliação Técnica pelo WhatsApp</a>
          </div>
          <div class="hero-badges">
            <span class="badge">Obras acima de 60m²</span>
            <span class="badge">Garantia de 5 anos</span>
            <span class="badge">Atendimento em {nome}</span>
          </div>
        </div>
        <div class="hero-media">Foto de obra {prep} {nome}<br>(inserir imagem real)</div>
      </div>
    </section>

    <section>
      <div class="container text-block">
        <div class="section-head left">
          <h2>Especialistas em Obras de Médio e Alto Padrão</h2>
        </div>
        <p>
          Nós focamos onde a excelência é inegociável: obras acima de 60m². Nossa equipe realiza a
          desmontagem técnica da estrutura antiga, adequação do projeto, instalação de mantas térmicas
          (subcoberturas) e a montagem completa com estruturas metálicas ou madeiramento de lei —
          atendendo condomínios, prédios comerciais e residências de alto padrão {prep} {nome}.
        </p>
        <h3>Tipos de Coberturas que Trabalhamos:</h3>
        <ul class="icon-list">
          <li>Telhas Termoacústicas (Sanduíche) para galpões e indústrias.</li>
          <li>Telhas Cerâmicas e de Concreto para residências de alto padrão e condomínios.</li>
          <li>Telhas Metálicas e Fibrocimento (linhas Brasilit e Eternit).</li>
        </ul>
      </div>
    </section>

    <section class="alt">
      <div class="container text-block">
        <div class="section-head left">
          <h2>Como funciona o nosso atendimento?</h2>
          <p>Desenvolvemos um método ágil para que síndicos, arquitetos e proprietários não percam tempo:</p>
        </div>
        <div class="steps">
          <div class="step">
            <div class="step-number">1</div>
            <h4>Contato Inicial</h4>
            <p>Você nos aciona pelo WhatsApp com fotos, endereço e o problema.</p>
          </div>
          <div class="step">
            <div class="step-number">2</div>
            <h4>Análise Expressa</h4>
            <p>Via tecnologia de mapeamento, levantamos as metragens e em 1 hora enviamos um orçamento estimativo.</p>
          </div>
          <div class="step">
            <div class="step-number">3</div>
            <h4>Visita Técnica</h4>
            <p>Com a estimativa aprovada, enviamos um técnico ao local para aferir medidas exatas e fechar o escopo final da obra.</p>
          </div>
          <div class="step">
            <div class="step-number">4</div>
            <h4>Execução com Limpeza</h4>
            <p>Obra entregue no prazo, com garantia de 5 anos e local limpo após a execução.</p>
          </div>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="cta-band">
          <h2>Transforme seu projeto em realidade com quem entende do assunto</h2>
          <p>Deixe as estruturas do seu prédio nas mãos de quem atua há mais de quatro décadas no setor de construção civil.</p>
          <div class="cta-actions">
            <a class="btn btn-primary" href="{wa_orcamento}" target="_blank" rel="noopener">Solicitar Avaliação Técnica pelo WhatsApp</a>
          </div>
        </div>
      </div>
    </section>

    <section class="alt related-areas">
      <div class="container">
        <div class="section-head left">
          <h2>Também atendemos estes bairros da Zona Sul</h2>
        </div>
        <ul>
            {outros_links}
        </ul>
        <p><a href="/areas-atendidas/">Ver todos os bairros atendidos →</a></p>
      </div>
    </section>
  </main>"""

    html = page_shell(head(title, description, path, schema), body)
    write_page(f"reforma-de-telhados-{slug}-sp", html)


# --------------------------------------------------------------------------
# HUB — /areas-atendidas/
# --------------------------------------------------------------------------
def build_areas_hub():
    path = "/areas-atendidas/"
    title = "Áreas Atendidas na Zona Sul de SP | Pórtico Telhados"
    description = (
        "Veja todos os bairros da Zona Sul de São Paulo atendidos pela Pórtico Telhados: "
        "Brooklin, Vila Mariana, Moema, Santo Amaro e muito mais. Orçamento rápido!"
    )
    schema = local_business_schema([b["nome"] for b in BAIRROS], f"{DOMINIO}{path}")

    items = "\n            ".join(
        f'<a href="/reforma-de-telhados-{b["slug"]}-sp/">Telhados {b["preposicao"]} {b["nome"]}</a>'
        for b in BAIRROS
    )

    body = f"""<main>
    <section class="hero">
      <div class="container">
        <p class="breadcrumb"><a href="/empresa-de-telhados-zona-sul-sp/">Início</a> / Áreas Atendidas</p>
        <h1>Áreas Atendidas: Construção e Reforma de Telhados em toda a Zona Sul de SP</h1>
        <p class="lead">
          A Pórtico Telhados atua em condomínios, prédios comerciais e residências de alto padrão em
          todos os principais bairros da Zona Sul de São Paulo. Selecione sua região abaixo para ver
          informações específicas de atendimento.
        </p>
      </div>
    </section>
    <section class="alt">
      <div class="container">
        <div class="areas-grid">
          {items}
        </div>
      </div>
    </section>
    <section>
      <div class="container">
        <div class="cta-band">
          <h2>Não encontrou seu bairro?</h2>
          <p>Atendemos toda a Zona Sul de São Paulo. Fale com a gente e confirme o atendimento na sua região.</p>
          <div class="cta-actions">
            <a class="btn btn-primary" href="{wa_link(TEL_ATENDIMENTO, 'Olá! Gostaria de saber se vocês atendem meu bairro na Zona Sul.')}" target="_blank" rel="noopener">Falar no WhatsApp</a>
          </div>
        </div>
      </div>
    </section>
  </main>"""

    html = page_shell(head(title, description, path, schema), body)
    write_page("areas-atendidas", html)


# --------------------------------------------------------------------------
# SITEMAP + ROBOTS
# --------------------------------------------------------------------------
def build_sitemap_and_robots():
    paths = [
        "/empresa-de-telhados-zona-sul-sp/",
        "/areas-atendidas/",
    ] + [f"/reforma-de-telhados-{b['slug']}-sp/" for b in BAIRROS]

    urls = "\n".join(
        f"  <url>\n    <loc>{DOMINIO}{p}</loc>\n    <changefreq>monthly</changefreq>\n  </url>"
        for p in paths
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n"
        "</urlset>\n"
    )
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)

    robots = f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n"
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)


def main():
    build_root_redirect()
    build_home()
    for b in BAIRROS:
        build_bairro_page(b)
    build_areas_hub()
    build_sitemap_and_robots()
    print(f"Gerado: {1 + 1 + len(BAIRROS) + 1} páginas + sitemap.xml + robots.txt")


if __name__ == "__main__":
    main()
