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
EMAIL_1 = "afrancarusso62@gmail.com"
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


# --------------------------------------------------------------------------
# Ícones e ilustração (SVG inline — não dependem de fotos/arquivos externos)
# --------------------------------------------------------------------------
ICON_PATHS = {
    "construcao": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "reforma": '<path d="M14.7 6.3a4 4 0 1 1-5.4 5.4L3 18v3h3l6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2-2z"/>',
    "manta": '<path d="M12 3 2 9l10 6 10-6-10-6z"/><path d="M2 15l10 6 10-6"/>',
    "garantia": '<path d="M12 2 4 5v6c0 5 3.5 8.5 8 11 4.5-2.5 8-6 8-11V5l-8-3z"/><path d="M9 12l2 2 4-4"/>',
    "seguranca": '<path d="M4 18a8 8 0 0 1 16 0"/><rect x="2" y="18" width="20" height="3" rx="1"/><line x1="12" y1="6" x2="12" y2="10"/>',
    "agilidade": '<path d="M13 2 3 14h7l-1 8 11-14h-7l1-6z"/>',
    "transparencia": '<path d="M6 2h9l3 3v17H6z"/><path d="M9 8h6M9 12h6M9 16h4"/>',
    "whatsapp": '<path d="M3 21l1.5-4.5A8 8 0 1 1 8 20L3 21z"/><path d="M8.5 9.5c0 3 2.5 5.5 5.5 5.5"/>',
    "telefone": '<path d="M4 4c0 9 7 16 16 16l2-4-6-2-2 2c-3-1.5-5-3.5-6-6l2-2-2-6z"/>',
    "email": '<path d="M3 5h18v14H3z"/><path d="m3 6 9 7 9-7"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>',
    "clipboard": '<path d="M9 4h6v3H9z"/><path d="M7 6h10v14H7z"/><path d="M9 12h6M9 16h6"/>',
    "chat": '<path d="M4 4h16v12H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.3-4.3"/>',
    "broom": '<path d="M13 3 5 19"/><path d="M13 3l6 3-8 5-3 8-4-4z"/>',
}


def icon(name):
    return (
        f'<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON_PATHS[name]}</svg>'
    )


HERO_ILLUSTRATION = """<svg viewBox="0 0 480 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ilustração de casa com telhado em reforma">
      <circle cx="400" cy="70" r="34" style="fill:var(--color-accent);opacity:.12"/>
      <circle cx="400" cy="70" r="19" style="fill:var(--color-accent);opacity:.35"/>
      <rect x="0" y="272" width="480" height="48" style="fill:var(--color-border)"/>
      <rect x="150" y="150" width="190" height="122" rx="4" style="fill:var(--color-primary)"/>
      <polygon points="130,150 245,64 360,150" style="fill:var(--color-accent)"/>
      <polygon points="130,150 245,64 245,150" style="fill:var(--color-accent-dark);opacity:.55"/>
      <line x1="150" y1="150" x2="340" y2="150" style="stroke:var(--color-accent-dark);stroke-width:4"/>
      <rect x="292" y="82" width="20" height="46" style="fill:var(--color-primary-light)"/>
      <rect x="292" y="82" width="20" height="10" style="fill:var(--color-primary)"/>
      <rect x="228" y="206" width="42" height="66" rx="3" style="fill:var(--color-bg-alt)"/>
      <circle cx="260" cy="240" r="2.5" style="fill:var(--color-accent)"/>
      <rect x="172" y="178" width="34" height="34" rx="3" style="fill:var(--color-bg-alt)"/>
      <line x1="189" y1="178" x2="189" y2="212" style="stroke:var(--color-primary);stroke-width:2"/>
      <line x1="172" y1="195" x2="206" y2="195" style="stroke:var(--color-primary);stroke-width:2"/>
      <rect x="284" y="178" width="34" height="34" rx="3" style="fill:var(--color-bg-alt)"/>
      <line x1="301" y1="178" x2="301" y2="212" style="stroke:var(--color-primary);stroke-width:2"/>
      <line x1="284" y1="195" x2="318" y2="195" style="stroke:var(--color-primary);stroke-width:2"/>
      <g style="stroke:var(--color-text-muted);stroke-width:3;stroke-linecap:round">
        <line x1="96" y1="272" x2="122" y2="140"/>
        <line x1="112" y1="272" x2="138" y2="140"/>
        <line x1="99" y1="240" x2="126" y2="236"/>
        <line x1="102" y1="208" x2="129" y2="204"/>
        <line x1="105" y1="176" x2="132" y2="172"/>
        <line x1="108" y1="150" x2="135" y2="148"/>
      </g>
    </svg>"""


def hero_media_html(caption):
    return (
        f'<div class="hero-media">{HERO_ILLUSTRATION}'
        f'<span class="hero-media-caption">{caption}</span></div>'
    )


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
  <link rel="stylesheet" href="../assets/css/style.css">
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
        <a class="btn btn-accent" href="{wa_link(TEL_ATENDIMENTO, 'Olá! Vim do site da Pórtico Telhados e gostaria de um orçamento.')}" target="_blank" rel="noopener">Solicitar Orçamento</a>
      </nav>
      <button class="nav-toggle" id="nav-toggle" aria-label="Abrir menu" aria-expanded="false">&#9776;</button>
    </div>
  </header>"""


def footer_html():
    return f"""<footer class="site-footer">
    <div class="container">
      <div class="footer-top">
        <a href="/empresa-de-telhados-zona-sul-sp/" class="logo">
          <span class="logo-mark">PT</span>
          Pórtico Telhados
        </a>
        <p style="margin:0;color:#b9c4cd;font-size:0.9rem">Soluções completas e seguras para o seu telhado</p>
      </div>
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
  <script src="../assets/js/main.js"></script>"""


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
    canonical_target = "/empresa-de-telhados-zona-sul-sp/"
    # Caminho relativo com nome de arquivo explícito: funciona tanto num
    # domínio publicado quanto abrindo o index.html direto do computador
    # (file://), onde caminhos absolutos ("/...") e pastas sem nome de
    # arquivo não são resolvidos automaticamente pelo navegador.
    nav_target = "empresa-de-telhados-zona-sul-sp/index.html"
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url={nav_target}">
  <link rel="canonical" href="{DOMINIO}{canonical_target}">
  <title>Pórtico Telhados | Empresa de Telhados na Zona Sul de SP</title>
  <script>window.location.replace("{nav_target}");</script>
</head>
<body>
  <p>Redirecionando para <a href="{nav_target}">{DOMINIO}{canonical_target}</a>...</p>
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
          <p class="eyebrow">Somos a Pórtico Telhados</p>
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
        {hero_media_html("Ilustração — substitua pelas fotos reais das obras")}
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
            <div class="card-media">{icon("construcao")}</div>
            <div class="card-body">
              <h4>Construção de Telhados Novos</h4>
              <p>Projetos do zero com estruturas metálicas ou de madeira, garantindo total estabilidade.</p>
              <a class="btn btn-outline-accent btn-sm btn-block" href="{wa_orcamento}" target="_blank" rel="noopener">Solicitar Orçamento</a>
            </div>
          </div>
          <div class="card">
            <div class="card-media">{icon("reforma")}</div>
            <div class="card-body">
              <h4>Reforma Estrutural (a partir de 60m²)</h4>
              <p>Modernização e adequação técnica de coberturas antigas para condomínios e galpões.</p>
              <a class="btn btn-outline-accent btn-sm btn-block" href="{wa_orcamento}" target="_blank" rel="noopener">Solicitar Orçamento</a>
            </div>
          </div>
          <div class="card">
            <div class="card-media">{icon("manta")}</div>
            <div class="card-body">
              <h4>Manta Térmica e Troca de Telhas</h4>
              <p>Conforto térmico e modernização com telhas cerâmicas, fibrocimento, termoacústicas (sanduíche) e muito mais.</p>
              <a class="btn btn-outline-accent btn-sm btn-block" href="{wa_orcamento}" target="_blank" rel="noopener">Solicitar Orçamento</a>
            </div>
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
            <div class="icon-badge icon-badge-sm">{icon("garantia")}</div>
            <strong>Garantia Sólida</strong>
            <p>5 anos de garantia estrutural para o seu telhado e 2 anos para calhas e rufos instalados.</p>
          </div>
          <div class="diff-item">
            <div class="icon-badge icon-badge-sm">{icon("seguranca")}</div>
            <strong>Segurança Total (NR-35)</strong>
            <p>Equipe própria, certificada para trabalho em altura e equipada com EPIs e ferramentas elétricas modernas.</p>
          </div>
          <div class="diff-item">
            <div class="icon-badge icon-badge-sm">{icon("agilidade")}</div>
            <strong>Agilidade no Orçamento</strong>
            <p>Envie o endereço e metragem via WhatsApp e receba uma estimativa de custos em até 1 hora (via análise no Google Maps), seguida de visita técnica especializada.</p>
          </div>
          <div class="diff-item">
            <div class="icon-badge icon-badge-sm">{icon("transparencia")}</div>
            <strong>Transparência Institucional</strong>
            <p>Emissão de Nota Fiscal, cronograma de obra respeitado e opções facilitadas de pagamento (Pix, Transferência e Boleto com parcelamento).</p>
          </div>
        </div>
      </div>
    </section>

    <section class="stat-band">
      <div class="container stat-grid">
        <div>
          <div class="stat-number">+40</div>
          <div class="stat-label">anos de experiência no setor</div>
        </div>
        <div>
          <div class="stat-number">5 anos</div>
          <div class="stat-label">de garantia estrutural</div>
        </div>
        <div>
          <div class="stat-number">1h</div>
          <div class="stat-label">para receber a estimativa</div>
        </div>
        <div>
          <div class="stat-number">NR-35</div>
          <div class="stat-label">equipe própria certificada</div>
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
        <div class="section-head">
          <p class="eyebrow">Dúvidas frequentes</p>
          <h2>Perguntas que síndicos e proprietários mais fazem</h2>
        </div>
        <div class="faq">
          <details class="faq-item">
            <summary>Como funciona o orçamento?</summary>
            <p>Envie o endereço e a metragem aproximada pelo WhatsApp e nossa equipe faz uma análise via mapeamento, retornando uma estimativa em até 1 hora. Depois, agendamos uma visita técnica para aferir as medidas exatas e fechar o escopo final da obra.</p>
          </details>
          <details class="faq-item">
            <summary>Qual a garantia da obra?</summary>
            <p>5 anos de garantia estrutural para o telhado e 2 anos para calhas e rufos instalados, com emissão de Nota Fiscal em todos os serviços.</p>
          </details>
          <details class="faq-item">
            <summary>Quais bairros da Zona Sul vocês atendem?</summary>
            <p>Atendemos toda a Zona Sul de São Paulo — Brooklin, Vila Mariana, Moema, Santo Amaro e diversos outros bairros da região. Veja a <a href="/areas-atendidas/">lista completa de áreas atendidas</a>.</p>
          </details>
          <details class="faq-item">
            <summary>Quais as formas de pagamento?</summary>
            <p>Pix, transferência bancária e boleto com opções de parcelamento, sempre com cronograma de obra respeitado e transparência institucional total.</p>
          </details>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="contact-split">
          <div class="contact-info">
            <p class="eyebrow">Fale com a gente</p>
            <h2>Pare de adiar a segurança do seu patrimônio</h2>
            <p>
              Sua obra precisa de profissionais de verdade. Seja no Brooklin, Vila Mariana ou qualquer
              bairro da Zona Sul, nossa equipe está pronta para avaliar o seu projeto com rapidez e precisão.
            </p>
            <ul class="contact-info-list">
              <li><span class="icon-badge icon-badge-sm">{icon("telefone")}</span> (11) 97642-7473 — Atendimento</li>
              <li><span class="icon-badge icon-badge-sm">{icon("relogio")}</span> Segunda a Sexta, 08h às 18h</li>
              <li><span class="icon-badge icon-badge-sm">{icon("email")}</span> {EMAIL_1}</li>
            </ul>
          </div>
          <div class="contact-card">
            <div class="icon-badge">{icon("whatsapp")}</div>
            <h3>Solicitar Orçamento</h3>
            <p>Fale agora com nossa equipe pelo WhatsApp e receba uma estimativa rápida, ou envie os detalhes do seu projeto por e-mail.</p>
            <a class="btn btn-primary btn-block" href="{wa_orcamento}" target="_blank" rel="noopener">Falar com um Engenheiro no WhatsApp</a>
            <a class="btn btn-outline btn-block" href="mailto:{EMAIL_1}?subject=Solicitação de orçamento - Telhado">Solicitar Orçamento por E-mail</a>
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
          <p class="eyebrow">Reforma de Telhados · {nome}</p>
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
        {hero_media_html(f"Ilustração — substitua por fotos reais de obras {prep} {nome}")}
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
        <p class="eyebrow">Onde atendemos</p>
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
