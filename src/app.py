import streamlit as st
import os
import html
from calculator import NutriCalculator
from validator import RecipeValidator
from ai_agent import NutrIAAgent

# Configuração da página (layout wide para permitir composição editorial assimétrica)
st.set_page_config(
    page_title="NutrIA — Gastronomia Inteligente & Criativa",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# DESIGN SYSTEM — MARCA DIGITAL DE GASTRONOMIA CONTEMPORÂNEA
# =========================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;0,9..144,800;1,9..144,600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #173F35;
    --vibrant-green: #286B4F;
    --lime: #D6E64B;
    --warm-yellow: #F2C94C;
    --terracotta: #E77B50;
    --coral: #EF795D;
    --cream: #FFF5E7;
    --warm-white: #FFFCF6;
    --ink: #20332C;
    --ink-soft: #4A5D55;
    --radius-2xl: 32px;
    --radius-xl: 24px;
    --radius-lg: 18px;
    --radius-md: 14px;
}

/* Fundo com atmosfera gastronômica vibrante e contrastante */
html, body, .stApp {
    background-color: var(--cream) !important;
    background-image:
        radial-gradient(circle at 0% 0%, rgba(231, 123, 80, 0.14) 0%, transparent 42%),
        radial-gradient(circle at 100% 15%, rgba(40, 107, 79, 0.15) 0%, transparent 45%),
        radial-gradient(circle at 50% 100%, rgba(242, 201, 76, 0.16) 0%, transparent 50%) !important;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: var(--ink) !important;
}

/* Remoção dos cromos padrão do Streamlit */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
}

.block-container {
    max-width: 1120px !important;
    padding-top: 2rem !important;
    padding-bottom: 5rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

/* =========================================================
   BARRA DE MARCA SUPERIOR (Editorial Masthead)
========================================================= */
.brand-masthead {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1.5rem;
    padding: 0.5rem 0.25rem;
}

.brand-identity {
    display: inline-flex;
    align-items: center;
    gap: 0.75rem;
}

.brand-monogram {
    width: 44px;
    height: 44px;
    border-radius: 14px;
    background: var(--forest);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8px 20px -4px rgba(23, 63, 53, 0.35);
}

.brand-wordmark {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 2rem;
    font-weight: 800;
    color: var(--forest);
    letter-spacing: -0.03em;
    line-height: 1;
}

.brand-wordmark span {
    color: var(--terracotta);
}

.brand-Location-tag {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: var(--forest);
    color: var(--lime);
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 0.45rem 1rem;
    border-radius: 999px;
}

/* =========================================================
   3. HERO EDITORIAL ASSIMÉTRICO (Texto + Fotografia Protagonista)
========================================================= */
.editorial-hero {
    background: linear-gradient(135deg, var(--forest) 0%, #1D5040 58%, var(--vibrant-green) 100%);
    border-radius: var(--radius-2xl);
    padding: 0;
    margin-bottom: 2.5rem;
    box-shadow: 0 28px 60px -18px rgba(23, 63, 53, 0.38);
    overflow: hidden;
    position: relative;
    border: 2px solid rgba(214, 230, 75, 0.22);
}

.hero-grid {
    display: grid;
    grid-template-columns: 1.12fr 0.88fr;
    align-items: stretch;
    min-height: 450px;
}

.hero-copy-column {
    padding: 3.5rem 3.25rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
    position: relative;
    z-index: 2;
}

.hero-pill-kicker {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    align-self: flex-start;
    background-color: var(--lime);
    color: var(--forest);
    font-weight: 800;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 0.42rem 1rem;
    border-radius: 999px;
    margin-bottom: 1.35rem;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.15);
}

.hero-brand-display {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--warm-yellow);
    letter-spacing: 0.02em;
    margin: 0 0 0.4rem 0;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.editorial-hero h1.hero-headline,
.hero-headline {
    font-family: 'Fraunces', Georgia, serif !important;
    font-size: 3.15rem !important;
    font-weight: 800 !important;
    color: #FFFFFF !important;
    line-height: 1.08 !important;
    letter-spacing: -0.025em !important;
    margin: 0 0 1.25rem 0 !important;
}

.editorial-hero h1.hero-headline em,
.hero-headline em {
    font-style: italic !important;
    color: #D6E64B !important;
    font-weight: 700 !important;
}

.editorial-hero p.hero-subcopy,
.hero-subcopy {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.12rem !important;
    font-weight: 400 !important;
    color: #FFFCF6 !important;
    line-height: 1.6 !important;
    margin: 0 0 2rem 0 !important;
    max-width: 490px !important;
}

/* Destaques culinários na base do Hero */
.hero-highlights-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin-top: auto;
    padding-top: 1.25rem;
    border-top: 1px solid rgba(255, 245, 231, 0.14);
}

.hero-stat-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    background: rgba(255, 252, 246, 0.10);
    border: 1px solid rgba(255, 252, 246, 0.18);
    color: var(--warm-white);
    font-size: 0.84rem;
    font-weight: 600;
    padding: 0.4rem 0.85rem;
    border-radius: 12px;
}

.hero-stat-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
}

/* Coluna da Fotografia Gastronômica Protagonista */
.hero-visual-column {
    position: relative;
    min-height: 420px;
    background: #102B24;
    overflow: hidden;
    display: flex;
    align-items: stretch;
}

.hero-food-photo {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    display: block;
    transform: scale(1.02);
    transition: transform 0.6s ease;
}

.editorial-hero:hover .hero-food-photo {
    transform: scale(1.06);
}

.hero-photo-overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, rgba(23, 63, 53, 0.65) 0%, rgba(23, 63, 53, 0.05) 35%, rgba(0, 0, 0, 0.25) 100%);
    pointer-events: none;
}

/* Selo flutuante gastronômico sobre a foto */
.hero-floating-card {
    position: absolute;
    bottom: 1.5rem;
    right: 1.5rem;
    background: rgba(255, 252, 246, 0.96);
    backdrop-filter: blur(8px);
    color: var(--ink);
    padding: 0.85rem 1.15rem;
    border-radius: 18px;
    box-shadow: 0 16px 32px rgba(0, 0, 0, 0.28);
    display: flex;
    align-items: center;
    gap: 0.85rem;
    max-width: 270px;
    border: 2px solid var(--warm-yellow);
}

.floating-thumb {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    object-fit: cover;
    flex-shrink: 0;
}

.floating-meta-title {
    font-family: 'Fraunces', serif;
    font-size: 0.92rem;
    font-weight: 700;
    color: var(--forest);
    margin: 0;
    line-height: 1.2;
}

.floating-meta-sub {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--terracotta);
    margin: 0.15rem 0 0 0;
}

/* =========================================================
   4. ÁREA DE INGREDIENTES (Seção de Alto Contraste e Personalidade)
========================================================= */
.kitchen-studio-header {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1rem;
    padding: 0 0.25rem;
}

.studio-title-group h2 {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 2.2rem;
    font-weight: 800;
    color: var(--forest);
    letter-spacing: -0.02em;
    margin: 0 0 0.3rem 0;
    line-height: 1.15;
}

.studio-title-group p {
    font-size: 1.05rem;
    color: var(--ink-soft);
    font-weight: 500;
    margin: 0;
}

.studio-step-badge {
    background: var(--terracotta);
    color: var(--warm-white);
    font-weight: 700;
    font-size: 0.82rem;
    padding: 0.45rem 0.95rem;
    border-radius: 999px;
    letter-spacing: 0.03em;
}

/* Estilização do stForm como Bancada Culinária */
div[data-testid="stForm"] {
    background: var(--warm-white) !important;
    border: 2px solid var(--forest) !important;
    border-radius: var(--radius-2xl) !important;
    padding: 2.25rem 2.5rem !important;
    box-shadow: 0 22px 48px -16px rgba(23, 63, 53, 0.14), 8px 8px 0px var(--vibrant-green) !important;
    margin-bottom: 2.75rem !important;
}

div[data-testid="stForm"] label p {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 800 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
    color: var(--vibrant-green) !important;
    margin-bottom: 0.45rem !important;
}

/* Campo de Entrada (Textarea) */
div[data-baseweb="textarea"] {
    background-color: var(--cream) !important;
    border: 2px solid rgba(23, 63, 53, 0.25) !important;
    border-radius: var(--radius-lg) !important;
    transition: all 0.2s ease !important;
}

div[data-baseweb="textarea"]:hover {
    border-color: var(--vibrant-green) !important;
}

div[data-baseweb="textarea"]:focus-within {
    background-color: #FFFFFF !important;
    border-color: var(--terracotta) !important;
    box-shadow: 0 0 0 4px rgba(231, 123, 80, 0.20) !important;
}

div[data-baseweb="textarea"] textarea {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.1rem !important;
    font-weight: 500 !important;
    color: var(--ink) !important;
    line-height: 1.55 !important;
    padding: 1.1rem 1.25rem !important;
    caret-color: var(--terracotta) !important;
}

div[data-baseweb="textarea"] textarea::placeholder {
    color: #798A82 !important;
    font-weight: 400 !important;
}

/* Chips Coloridos de Sugestões de Ingredientes */
.colorful-chips-bar {
    margin-top: 0.85rem;
    margin-bottom: 1.35rem;
}

.chips-label {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-soft);
    display: block;
    margin-bottom: 0.6rem;
}

.chips-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
}

.gastro-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.48rem 0.95rem;
    border-radius: 999px;
    font-size: 0.86rem;
    font-weight: 700;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    cursor: default;
}

.gastro-chip:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(0, 0, 0, 0.08);
}

.chip-terracotta {
    background-color: var(--terracotta);
    color: var(--warm-white);
}

.chip-forest {
    background-color: var(--vibrant-green);
    color: var(--warm-white);
}

.chip-yellow {
    background-color: var(--warm-yellow);
    color: var(--forest);
}

.chip-lime {
    background-color: var(--lime);
    color: var(--forest);
}

.chip-coral {
    background-color: var(--coral);
    color: var(--warm-white);
}

/* Botão Principal: "Criar minha receita" */
div[data-testid="stFormSubmitButton"] > button {
    width: 100% !important;
    background: linear-gradient(135deg, var(--terracotta) 0%, var(--coral) 100%) !important;
    color: var(--warm-white) !important;
    border: 2px solid var(--forest) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.05rem 2rem !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.12rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 12px 28px -6px rgba(231, 123, 80, 0.55), 0 4px 0px var(--forest) !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
    cursor: pointer !important;
}

div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(135deg, #D9693E 0%, #E06346 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 16px 32px -6px rgba(231, 123, 80, 0.68), 0 6px 0px var(--forest) !important;
}

div[data-testid="stFormSubmitButton"] > button:active {
    transform: translateY(1px) !important;
    box-shadow: 0 6px 14px -4px rgba(231, 123, 80, 0.5), 0 2px 0px var(--forest) !important;
}

div[data-testid="stFormSubmitButton"] > button p {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.12rem !important;
    font-weight: 800 !important;
    color: var(--warm-white) !important;
}

/* =========================================================
   VITRINE EDITORIAL DE INSPIRAÇÃO (Quando nenhuma receita foi gerada)
========================================================= */
.inspiration-showcase {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.25rem;
    margin-top: 0.5rem;
}

.showcase-card {
    border-radius: var(--radius-xl);
    overflow: hidden;
    position: relative;
    min-height: 220px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    padding: 1.4rem;
    color: var(--warm-white);
    box-shadow: 0 16px 34px -12px rgba(23, 63, 53, 0.22);
    border: 2px solid var(--forest);
}

.showcase-bg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    z-index: 1;
    transition: transform 0.45s ease;
}

.showcase-card:hover .showcase-bg {
    transform: scale(1.07);
}

.showcase-Scrim {
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(23, 63, 53, 0.08) 0%, rgba(23, 63, 53, 0.88) 100%);
    z-index: 2;
}

.showcase-content {
    position: relative;
    z-index: 3;
}

.showcase-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    padding: 0.25rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.45rem;
}

.showcase-title {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.2rem;
    font-weight: 700;
    margin: 0 0 0.2rem 0;
    color: var(--warm-white);
    line-height: 1.25;
}

.showcase-desc {
    font-size: 0.84rem;
    color: rgba(255, 245, 231, 0.88);
    margin: 0;
}

/* =========================================================
   6. RESULTADO DA RECEITA — COMPOSIÇÃO COM PERSONALIDADE
========================================================= */
.recipe-showcase-banner {
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    background: var(--forest);
    border-radius: var(--radius-2xl);
    overflow: hidden;
    margin-top: 0.5rem;
    margin-bottom: 1.75rem;
    border: 2px solid var(--forest);
    box-shadow: 0 24px 50px -16px rgba(23, 63, 53, 0.35);
}

.recipe-banner-info {
    padding: 2.75rem 2.75rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.recipe-kicker-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    align-self: flex-start;
    background: var(--lime);
    color: var(--forest);
    font-size: 0.78rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 0.38rem 0.9rem;
    border-radius: 999px;
    margin-bottom: 1rem;
}

.recipe-display-title {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 2.65rem;
    font-weight: 800;
    color: var(--warm-white);
    line-height: 1.12;
    letter-spacing: -0.02em;
    margin: 0 0 1.5rem 0;
}

.recipe-pills-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.85rem;
}

.recipe-stat-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.6rem 1.15rem;
    border-radius: 14px;
    font-size: 0.95rem;
    font-weight: 700;
}

.pill-time {
    background: var(--warm-yellow);
    color: var(--forest);
}

.pill-portions {
    background: var(--terracotta);
    color: var(--warm-white);
}

.pill-verified {
    background: rgba(255, 252, 246, 0.14);
    color: var(--warm-white);
    border: 1px solid rgba(255, 252, 246, 0.25);
}

.recipe-banner-photo-wrap {
    position: relative;
    min-height: 290px;
    background: #102B24;
}

.recipe-banner-photo {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.recipe-banner-photo-scrim {
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, var(--forest) 0%, transparent 35%);
}

/* Grid Assimétrico: Ingredientes (Esquerda) + Preparo (Direita) */
.recipe-body-grid {
    display: grid;
    grid-template-columns: 0.92fr 1.08fr;
    gap: 1.5rem;
    margin-bottom: 1.75rem;
    align-items: start;
}

/* Coluna de Ingredientes (Fundo Verde Vibrante / Destaque) */
.ingredients-panel {
    background: var(--vibrant-green);
    color: var(--warm-white);
    border-radius: var(--radius-xl);
    padding: 2rem;
    border: 2px solid var(--forest);
    box-shadow: 0 16px 36px -12px rgba(23, 63, 53, 0.22);
}

.panel-heading-light {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--warm-white);
    margin: 0 0 0.3rem 0;
}

.panel-sub-light {
    font-size: 0.88rem;
    color: rgba(255, 245, 231, 0.82);
    margin: 0 0 1.35rem 0;
}

.ing-stack {
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
}

.ing-card-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    background: rgba(23, 63, 53, 0.55);
    border: 1px solid rgba(255, 252, 246, 0.18);
    border-radius: var(--radius-md);
    padding: 0.8rem 1rem;
}

.ing-card-name {
    font-size: 0.98rem;
    font-weight: 600;
    color: var(--warm-white);
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

.ing-marker {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--lime);
    flex-shrink: 0;
}

.ing-card-qty {
    background: var(--warm-yellow);
    color: var(--forest);
    font-weight: 800;
    font-size: 0.86rem;
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
    white-space: nowrap;
}

/* Coluna de Modo de Preparo (Fundo Branco Quente com Borda Estrutural) */
.prep-panel {
    background: var(--warm-white);
    border-radius: var(--radius-xl);
    padding: 2rem;
    border: 2px solid var(--forest);
    box-shadow: 0 16px 36px -12px rgba(23, 63, 53, 0.14);
}

.panel-heading-dark {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--forest);
    margin: 0 0 0.3rem 0;
}

.panel-sub-dark {
    font-size: 0.88rem;
    color: var(--ink-soft);
    margin: 0 0 1.35rem 0;
}

.prep-list {
    display: flex;
    flex-direction: column;
    gap: 0.9rem;
}

.prep-item {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    background: var(--cream);
    border: 1.5px solid rgba(23, 63, 53, 0.12);
    border-radius: var(--radius-md);
    padding: 1.05rem 1.2rem;
}

.prep-num-badge {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.02rem;
    font-weight: 800;
    width: 36px;
    height: 36px;
    border-radius: 12px;
    background: var(--terracotta);
    color: var(--warm-white);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.prep-step-copy {
    font-size: 0.98rem;
    line-height: 1.6;
    color: var(--ink);
    font-weight: 500;
    margin: 0;
}

/* Seção de Informações Nutricionais (Cards com diferentes tonalidades da paleta) */
.nutrition-showcase-section {
    background: var(--warm-white);
    border: 2px solid var(--forest);
    border-radius: var(--radius-2xl);
    padding: 2.25rem;
    margin-bottom: 1.75rem;
    box-shadow: 0 18px 40px -14px rgba(23, 63, 53, 0.14);
}

.nutrition-top-bar {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 1.35rem;
}

.nutrition-top-bar h3 {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.65rem;
    font-weight: 800;
    color: var(--forest);
    margin: 0;
}

.nutrition-top-bar span {
    font-size: 0.86rem;
    font-weight: 700;
    color: var(--vibrant-green);
    background: rgba(40, 107, 79, 0.12);
    padding: 0.32rem 0.8rem;
    border-radius: 999px;
}

.macro-colorful-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 1rem;
}

.macro-tile {
    border-radius: var(--radius-lg);
    padding: 1.35rem 1rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 125px;
    border: 2px solid var(--forest);
    transition: transform 0.2s ease;
}

.macro-tile:hover {
    transform: translateY(-3px);
}

/* Tonalidades distintas da identidade para cada nutriente */
.tile-kcal {
    background: var(--forest);
    color: var(--warm-white);
}

.tile-protein {
    background: var(--terracotta);
    color: var(--warm-white);
}

.tile-carbs {
    background: var(--warm-yellow);
    color: var(--forest);
}

.tile-fat {
    background: var(--coral);
    color: var(--warm-white);
}

.tile-fiber {
    background: var(--lime);
    color: var(--forest);
}

.macro-tile-label {
    font-size: 0.78rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    opacity: 0.92;
}

.macro-tile-value {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.85rem;
    font-weight: 800;
    line-height: 1.1;
    margin-top: 0.5rem;
}

.macro-tile-unit {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    margin-left: 0.15rem;
}

/* Seção de Substituições Criativas */
.swaps-banner {
    background: linear-gradient(135deg, var(--warm-yellow) 0%, #F7D774 100%);
    border: 2px solid var(--forest);
    border-radius: var(--radius-xl);
    padding: 1.75rem 2rem;
    margin-bottom: 1.75rem;
    color: var(--forest);
    box-shadow: 0 14px 30px -10px rgba(23, 63, 53, 0.15);
}

.swaps-banner h4 {
    font-family: 'Fraunces', Georgia, serif;
    font-size: 1.35rem;
    font-weight: 800;
    color: var(--forest);
    margin: 0 0 1rem 0;
}

.swaps-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 0.75rem;
}

.swap-pill-card {
    background: var(--warm-white);
    border: 1.5px solid var(--forest);
    border-radius: 12px;
    padding: 0.75rem 1rem;
    font-size: 0.92rem;
    font-weight: 600;
    color: var(--ink);
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.45rem;
}

.swap-highlight {
    background: var(--forest);
    color: var(--lime);
    font-weight: 700;
    padding: 0.18rem 0.6rem;
    border-radius: 6px;
}

/* Alerta de Dados Nutricionais Incompletos */
.incomplete-warning-box {
    background: var(--coral);
    color: var(--warm-white);
    border: 2px solid var(--forest);
    border-radius: var(--radius-lg);
    padding: 1.15rem 1.5rem;
    margin-bottom: 1.5rem;
    font-size: 0.96rem;
    font-weight: 600;
    line-height: 1.5;
}

/* Botão Secundário: "Criar outra receita" */
div.stButton > button {
    width: 100% !important;
    background-color: var(--forest) !important;
    color: var(--lime) !important;
    border: 2px solid var(--forest) !important;
    border-radius: var(--radius-lg) !important;
    padding: 0.95rem 1.75rem !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1.05rem !important;
    font-weight: 800 !important;
    transition: all 0.2s ease !important;
}

div.stButton > button:hover {
    background-color: var(--vibrant-green) !important;
    color: var(--warm-white) !important;
    transform: translateY(-2px) !important;
}

div.stButton > button p {
    color: inherit !important;
    font-weight: 800 !important;
    font-size: 1.05rem !important;
}

/* =========================================================
   8. RESPONSIVIDADE (Mobile, Tablet, Notebook, Desktop)
========================================================= */
@media (max-width: 900px) {
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    .hero-grid {
        grid-template-columns: 1fr;
    }

    .hero-copy-column {
        padding: 2.25rem 1.65rem;
    }

    .editorial-hero h1.hero-headline,
    .hero-headline {
        font-size: 2.25rem !important;
    }

    .hero-visual-column {
        min-height: 300px;
        max-height: 340px;
    }

    .hero-photo-overlay {
        background: linear-gradient(180deg, rgba(23, 63, 53, 0.5) 0%, transparent 40%, rgba(0, 0, 0, 0.35) 100%);
    }

    .inspiration-showcase {
        grid-template-columns: 1fr;
    }

    .recipe-showcase-banner {
        grid-template-columns: 1fr;
    }

    .recipe-banner-info {
        padding: 2rem 1.5rem;
    }

    .recipe-display-title {
        font-size: 1.95rem;
    }

    .recipe-banner-photo-wrap {
        min-height: 220px;
        max-height: 260px;
    }

    .recipe-banner-photo-scrim {
        background: linear-gradient(180deg, var(--forest) 0%, transparent 40%);
    }

    .recipe-body-grid {
        grid-template-columns: 1fr;
    }

    .macro-colorful-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .tile-kcal {
        grid-column: span 2;
    }

    div[data-testid="stForm"] {
        padding: 1.5rem 1.25rem !important;
    }
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def init_backend():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'tabela-nutricional.csv')
    calc = NutriCalculator(csv_path)
    validator = RecipeValidator(calc)
    agent = NutrIAAgent(calc, validator)
    return calc, validator, agent

calc, validator, agent = init_backend()

# =========================================================
# MASTHEAD DA MARCA
# =========================================================
st.markdown("""
<header class="brand-masthead">
    <div class="brand-identity">
        <span class="brand-monogram" aria-hidden="true">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M18 3C11.5 3 5.5 8 5.5 15C5.5 17.5 6.5 19.5 8 21C15 21 20.5 15.5 20.5 8.5C20.5 5.8 19.5 4 18 3Z" fill="#D6E64B"/>
                <path d="M6 20C10 16 14 12 17.5 8.5" stroke="#173F35" stroke-width="2" stroke-linecap="round"/>
            </svg>
        </span>
        <span class="brand-wordmark">Nutr<span>IA</span></span>
    </div>
    <div class="brand-Location-tag">Gastronomia Inteligente &bull; Base TACO/IBGE</div>
</header>
""", unsafe_allow_html=True)

# =========================================================
# 3. HERO — LAYOUT EDITORIAL COM TEXTO E FOTOGRAFIA PROTAGONISTA
# =========================================================
st.markdown("""
<section class="editorial-hero" aria-label="Destaque Principal NutrIA">
    <div class="hero-grid">
        <div class="hero-copy-column">
            <span class="hero-pill-kicker">Cozinha Criativa &amp; Nutricionalmente Precisa</span>
            <p class="hero-brand-display">NutrIA</p>
            <h1 class="hero-headline">Seu próximo prato começa com <em>o que você já tem.</em></h1>
            <p class="hero-subcopy">
                Abra sua geladeira. Conte o que encontrou. Deixe a NutrIA criar novas possibilidades.
            </p>
            <div class="hero-highlights-strip">
                <span class="hero-stat-badge">
                    <span class="hero-stat-dot" style="background: #D6E64B;"></span>
                    Receitas sob medida
                </span>
                <span class="hero-stat-badge">
                    <span class="hero-stat-dot" style="background: #F2C94C;"></span>
                    Cálculo real por porção
                </span>
                <span class="hero-stat-badge">
                    <span class="hero-stat-dot" style="background: #EF795D;"></span>
                    Zero desperdício
                </span>
            </div>
        </div>
        <div class="hero-visual-column">
            <img
                class="hero-food-photo"
                src="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=1200&q=85"
                alt="Tigela gastronômica vibrante com ingredientes frescos, vegetais coloridos, ovos e proteínas"
            />
            <div class="hero-photo-overlay"></div>
            <div class="hero-floating-card">
                <img
                    class="floating-thumb"
                    src="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=300&q=80"
                    alt="Prato colorido saudável"
                />
                <div>
                    <p class="floating-meta-title">Do simples ao extraordinário</p>
                    <p class="floating-meta-sub">Macronutrientes calculados na hora</p>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# Verificação de API Key amigável
if not agent.api_key:
    st.warning("Para começar a criar suas receitas, configure a variável de ambiente GEMINI_API_KEY e recarregue a página.")
    st.stop()

# Estado da aplicação
if 'recipe_result' not in st.session_state:
    st.session_state.recipe_result = None

# =========================================================
# 4. ÁREA DE INGREDIENTES (Bancada Criativa)
# =========================================================
st.markdown("""
<div class="kitchen-studio-header">
    <div class="studio-title-group">
        <h2>O que temos para preparar hoje?</h2>
        <p>Conte quais ingredientes estão disponíveis e vamos criar algo delicioso.</p>
    </div>
    <span class="studio-step-badge">Passo Único &bull; Sua Despensa</span>
</div>
""", unsafe_allow_html=True)

with st.form("recipe_form"):
    user_input = st.text_area(
        "Ingredientes disponíveis na sua cozinha",
        placeholder="Ex.: frango, arroz, cenoura e ovo",
        height=125
    )
    st.markdown("""
        <div class="colorful-chips-bar">
            <span class="chips-label">Combinações populares para testar agora:</span>
            <div class="chips-wrap">
                <span class="gastro-chip chip-terracotta">Frango + Arroz + Cenoura + Ovo</span>
                <span class="gastro-chip chip-forest">Carne bovina + Batata + Brócolis</span>
                <span class="gastro-chip chip-yellow">Peixe + Batata-doce + Abobrinha</span>
                <span class="gastro-chip chip-lime">Ovo + Tomate + Queijo + Cebola</span>
                <span class="gastro-chip chip-coral">Aveia + Banana + Leite + Maçã</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    submit_btn = st.form_submit_button("Criar minha receita")

if submit_btn:
    if not user_input.strip():
        st.warning("Conte para nós quais ingredientes você tem disponível antes de criar a receita.")
    else:
        with st.spinner("Combinando sabores e calculando os nutrientes exatos da sua receita..."):
            # Fluxo preservado: IA -> Validador -> JSON
            ai_recipe = agent.generate_recipe(user_input)
            
            if "error" in ai_recipe:
                st.error(ai_recipe["error"])
            else:
                # Motor Nutricional (NutriCalculator)
                try:
                    final_calculated = calc.calculate_recipe(ai_recipe)
                    st.session_state.recipe_result = {
                        "ai_data": ai_recipe,
                        "calc_data": final_calculated
                    }
                    st.rerun()
                except Exception:
                    st.error("Tive um probleminha para calcular os nutrientes. Poderia tentar novamente?")

# Vitrine visual quando ainda não há receita gerada (evita sensação de página vazia)
if not st.session_state.recipe_result:
    st.markdown("""
    <section class="inspiration-showcase" aria-label="Pilares Gastronômicos NutrIA">
        <article class="showcase-card">
            <img class="showcase-bg" src="https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=700&q=80" alt="Prato equilibrado do dia a dia" />
            <div class="showcase-Scrim"></div>
            <div class="showcase-content">
                <span class="showcase-tag" style="background: #D6E64B; color: #173F35;">Cozinha Real</span>
                <h3 class="showcase-title">Feito para a sua rotina</h3>
                <p class="showcase-desc">Aproveite os ingredientes reais da sua geladeira com preparos descomplicados.</p>
            </div>
        </article>
        <article class="showcase-card">
            <img class="showcase-bg" src="https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=700&q=80" alt="Ingredientes frescos e nutritivos" />
            <div class="showcase-Scrim"></div>
            <div class="showcase-content">
                <span class="showcase-tag" style="background: #F2C94C; color: #173F35;">Precisão TACO/IBGE</span>
                <h3 class="showcase-title">Nutrição sem achismos</h3>
                <p class="showcase-desc">Calorias, proteínas, carboidratos, gorduras e fibras calculados por porção.</p>
            </div>
        </article>
        <article class="showcase-card">
            <img class="showcase-bg" src="https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=700&q=80" alt="Mesa gastronômica contemporânea" />
            <div class="showcase-Scrim"></div>
            <div class="showcase-content">
                <span class="showcase-tag" style="background: #EF795D; color: #FFFCF6;">Zero Culpa</span>
                <h3 class="showcase-title">Sabor &amp; acolhimento</h3>
                <p class="showcase-desc">Sugestões inteligentes de substituição para adaptar cada prato ao seu gosto.</p>
            </div>
        </article>
    </section>
    """, unsafe_allow_html=True)

# =========================================================
# 6. RESULTADO DA RECEITA
# =========================================================
if st.session_state.recipe_result:
    ai_data = st.session_state.recipe_result["ai_data"]
    calc_data = st.session_state.recipe_result["calc_data"]
    
    nome_receita = html.escape(str(ai_data['nome']))
    tempo_min = html.escape(str(ai_data['tempo_minutos']))
    porcoes_num = html.escape(str(ai_data['porcoes']))
    porcoes_label = "porção" if str(ai_data['porcoes']) == "1" else "porções"

    # Aviso caso o cálculo nutricional esteja incompleto
    if calc_data.get('is_incomplete', False):
        st.markdown("""
            <div class="incomplete-warning-box">
                Conseguimos elaborar a sua receita, mas alguns ingredientes não possuem dados nutricionais completos validados na base. Por segurança, os valores nutricionais por porção não foram exibidos.
            </div>
        """, unsafe_allow_html=True)

    # Banner Principal da Receita Gerada com Fotografia Gastronômica
    st.markdown(f"""
        <div class="recipe-showcase-banner">
            <div class="recipe-banner-info">
                <span class="recipe-kicker-badge">Criação Exclusiva NutrIA</span>
                <h2 class="recipe-display-title">{nome_receita}</h2>
                <div class="recipe-pills-row">
                    <span class="recipe-stat-pill pill-time">Tempo: {tempo_min} min</span>
                    <span class="recipe-stat-pill pill-portions">Rendimento: {porcoes_num} {porcoes_label}</span>
                    <span class="recipe-stat-pill pill-verified">Base Oficial TACO/IBGE</span>
                </div>
            </div>
            <div class="recipe-banner-photo-wrap">
                <img
                    class="recipe-banner-photo"
                    src="https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=900&q=85"
                    alt="Apresentação gastronômica da receita sugerida"
                />
                <div class="recipe-banner-photo-scrim"></div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Construção de Ingredientes
    ing_items_html = ""
    for ing in calc_data['ingredientes']:
        if 'error' in ing:
            ing_id = html.escape(str(ing['id']))
            ing_qtd = html.escape(str(ing['quantidade']))
            ing_err = html.escape(str(ing['error']))
            ing_items_html += f"""
                <div class="ing-card-row" style="background: rgba(239, 121, 93, 0.35); border-color: #EF795D;">
                    <span class="ing-card-name"><span class="ing-marker" style="background: #EF795D;"></span>{ing_id}</span>
                    <span class="ing-card-qty" style="background: #EF795D; color: #FFFCF6;">{ing_qtd} ({ing_err})</span>
                </div>
            """
        else:
            nome_amigavel = html.escape(str(ing.get('nome', ing['id'])))
            qtd_val = ing['quantidade']
            if isinstance(qtd_val, float) and qtd_val.is_integer():
                qtd_val = int(qtd_val)
            unidade_str = html.escape(str(ing['unidade']))
            ing_items_html += f"""
                <div class="ing-card-row">
                    <span class="ing-card-name"><span class="ing-marker"></span>{nome_amigavel}</span>
                    <span class="ing-card-qty">{qtd_val} {unidade_str}</span>
                </div>
            """

    # Construção do Modo de Preparo
    steps_html = ""
    for i, passo in enumerate(ai_data['modo_preparo'], 1):
        passo_escaped = html.escape(str(passo))
        steps_html += f"""
            <div class="prep-item">
                <div class="prep-num-badge">{i}</div>
                <p class="prep-step-copy">{passo_escaped}</p>
            </div>
        """

    # Renderização do Grid Assimétrico: Ingredientes (Verde Vibrante) + Preparo (Branco Quente)
    st.markdown(f"""
        <div class="recipe-body-grid">
            <div class="ingredients-panel">
                <h3 class="panel-heading-light">Ingredientes</h3>
                <p class="panel-sub-light">Quantidades dimensionadas para {porcoes_num} {porcoes_label}</p>
                <div class="ing-stack">
                    {ing_items_html}
                </div>
            </div>
            <div class="prep-panel">
                <h3 class="panel-heading-dark">Modo de preparo</h3>
                <p class="panel-sub-dark">Siga as etapas na ordem indicada para melhor resultado</p>
                <div class="prep-list">
                    {steps_html}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Informações Nutricionais por Porção (Tonalidades ricas da paleta)
    if not calc_data.get('is_incomplete', False):
        por_porcao = calc_data['por_porcao']
        st.markdown(f"""
            <div class="nutrition-showcase-section">
                <div class="nutrition-top-bar">
                    <h3>Informações nutricionais por porção</h3>
                    <span>Cálculo auditado pelo NutriCalculator</span>
                </div>
                <div class="macro-colorful-grid">
                    <div class="macro-tile tile-kcal">
                        <span class="macro-tile-label">Energia / Calorias</span>
                        <div class="macro-tile-value">{por_porcao['kcal']}<span class="macro-tile-unit">kcal</span></div>
                    </div>
                    <div class="macro-tile tile-protein">
                        <span class="macro-tile-label">Proteínas</span>
                        <div class="macro-tile-value">{por_porcao['proteinas']}<span class="macro-tile-unit">g</span></div>
                    </div>
                    <div class="macro-tile tile-carbs">
                        <span class="macro-tile-label">Carboidratos</span>
                        <div class="macro-tile-value">{por_porcao['carboidratos']}<span class="macro-tile-unit">g</span></div>
                    </div>
                    <div class="macro-tile tile-fat">
                        <span class="macro-tile-label">Gorduras</span>
                        <div class="macro-tile-value">{por_porcao['gorduras']}<span class="macro-tile-unit">g</span></div>
                    </div>
                    <div class="macro-tile tile-fiber">
                        <span class="macro-tile-label">Fibras</span>
                        <div class="macro-tile-value">{por_porcao['fibras']}<span class="macro-tile-unit">g</span></div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # Substituições Possíveis
    if ai_data.get('substituicoes'):
        swaps_html = ""
        for sub in ai_data['substituicoes']:
            orig = html.escape(str(sub['ingrediente_original']))
            subst = html.escape(str(sub['substituto']))
            swaps_html += f"""
                <div class="swap-pill-card">
                    <span>Troque</span>
                    <span class="swap-highlight">{orig}</span>
                    <span>por</span>
                    <span class="swap-highlight" style="background: #E77B50; color: #FFFCF6;">{subst}</span>
                </div>
            """
        st.markdown(f"""
            <div class="swaps-banner">
                <h4>Substituições possíveis na sua receita</h4>
                <div class="swaps-grid">
                    {swaps_html}
                </div>
            </div>
        """, unsafe_allow_html=True)

    if st.button("Criar outra receita"):
        st.session_state.recipe_result = None
        st.rerun()
