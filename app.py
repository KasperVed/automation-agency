from flask import Flask, request, jsonify, render_template_string
import os
import anthropic
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import requests
import re

app = Flask(__name__)

CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY", "")
GMAIL = os.environ.get("GMAIL", "kaspervedel.work@gmail.com")
GMAIL_APP_KODE = os.environ.get("GMAIL_APP_KODE", "whfe bdaz squp qiob")

SIDE = """
<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Kasper Vedel — Automation Specialist</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet"/>
<style>
*{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;}
body{background:#050508;color:#e0e0f0;font-family:'DM Mono',monospace;min-height:100vh;overflow-x:hidden;}

/* NAV */
nav{position:fixed;top:0;left:0;width:100%;z-index:50;padding:20px 40px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #0d0d14;background:rgba(5,5,8,0.95);backdrop-filter:blur(12px);}
.nav-logo{font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#fff;}
.nav-logo span{color:#00ff88;}
.nav-links{display:flex;gap:32px;align-items:center;}
.nav-links a{font-size:12px;color:#6b6b8a;text-decoration:none;transition:color 0.2s;}
.nav-links a:hover{color:#fff;}
.nav-cta{background:#00ff88;color:#000;font-family:'Syne',sans-serif;font-size:12px;font-weight:700;padding:10px 20px;text-decoration:none;}
.nav-cta:hover{background:#00cc6a;}

/* HERO */
.hero{max-width:1000px;margin:0 auto;padding:160px 24px 100px;text-align:center;}
.hero-badge{display:inline-block;background:#0d0d14;border:1px solid #1e1e2e;color:#00ff88;font-size:11px;padding:6px 16px;margin-bottom:32px;letter-spacing:1px;}
h1{font-family:'Syne',sans-serif;font-size:clamp(40px,7vw,80px);font-weight:800;color:#fff;line-height:1.0;margin-bottom:24px;letter-spacing:-3px;}
h1 span{color:#00ff88;}
.hero-sub{font-size:16px;color:#6b6b8a;margin-bottom:48px;line-height:1.8;max-width:600px;margin-left:auto;margin-right:auto;}
.hero-btns{display:flex;gap:16px;justify-content:center;flex-wrap:wrap;margin-bottom:80px;}
.btn-primary{background:#00ff88;color:#000;font-family:'Syne',sans-serif;font-size:14px;font-weight:700;padding:16px 32px;border:none;cursor:pointer;text-decoration:none;display:inline-block;transition:background 0.2s;}
.btn-primary:hover{background:#00cc6a;}
.btn-ghost{background:transparent;color:#e0e0f0;font-family:'Syne',sans-serif;font-size:14px;font-weight:700;padding:16px 32px;border:1px solid #1e1e2e;cursor:pointer;text-decoration:none;display:inline-block;transition:all 0.2s;}
.btn-ghost:hover{border-color:#00ff88;color:#00ff88;}

/* TICKER */
.ticker{background:#00ff88;padding:12px 0;overflow:hidden;white-space:nowrap;margin-bottom:0;}
.ticker-inner{display:inline-block;animation:ticker 20s linear infinite;}
.ticker span{font-family:'Syne',sans-serif;font-size:12px;font-weight:700;color:#000;margin:0 32px;letter-spacing:2px;}
@keyframes ticker{from{transform:translateX(0)}to{transform:translateX(-50%)}}

/* STATS */
.stats{display:flex;justify-content:center;gap:64px;flex-wrap:wrap;padding:64px 24px;border-bottom:1px solid #0d0d14;}
.stat{text-align:center;}
.stat-tal{font-family:'Syne',sans-serif;font-size:48px;font-weight:800;color:#00ff88;line-height:1;}
.stat-label{font-size:11px;color:#6b6b8a;margin-top:8px;letter-spacing:1px;}

/* SECTIONS */
.section{max-width:1000px;margin:0 auto;padding:100px 24px;}
.section-label{font-size:11px;color:#00ff88;letter-spacing:2px;margin-bottom:16px;text-align:center;}
h2{font-family:'Syne',sans-serif;font-size:clamp(28px,4vw,48px);font-weight:800;color:#fff;text-align:center;margin-bottom:16px;letter-spacing:-1px;}
.section-sub{font-size:14px;color:#6b6b8a;text-align:center;margin-bottom:64px;line-height:1.7;max-width:600px;margin-left:auto;margin-right:auto;}

/* SERVICES GRID */
.services{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin-bottom:2px;}
.services-bottom{display:grid;grid-template-columns:repeat(2,1fr);gap:2px;}
@media(max-width:800px){.services,.services-bottom{grid-template-columns:1fr;}}
.service{background:#0d0d14;padding:40px;transition:all 0.2s;position:relative;overflow:hidden;}
.service:hover{background:#0f0f18;}
.service::after{content:'';position:absolute;bottom:0;left:0;width:0;height:2px;background:#00ff88;transition:width 0.3s;}
.service:hover::after{width:100%;}
.service-icon{font-size:36px;margin-bottom:20px;}
.service h3{font-family:'Syne',sans-serif;font-size:17px;font-weight:800;color:#fff;margin-bottom:10px;}
.service p{font-size:12px;color:#6b6b8a;line-height:1.7;margin-bottom:20px;}
.service-pris{font-family:'Syne',sans-serif;font-size:13px;color:#00ff88;font-weight:700;}
.service-tags{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px;}
.tag{background:#1a1a2e;color:#6b6b8a;font-size:10px;padding:3px 8px;letter-spacing:0.5px;}
.live-badge{position:absolute;top:16px;right:16px;background:#00ff8820;color:#00ff88;font-size:10px;padding:4px 10px;font-family:'Syne',sans-serif;font-weight:700;letter-spacing:1px;border:1px solid #00ff8840;}

/* DEMO */
.demo-wrapper{background:#0a0a12;border:1px solid #1e1e2e;padding:0;overflow:hidden;}
.demo-tabs{display:flex;border-bottom:1px solid #1e1e2e;}
.demo-tab{flex:1;padding:16px;font-family:'Syne',sans-serif;font-size:12px;font-weight:700;color:#6b6b8a;background:none;border:none;cursor:pointer;letter-spacing:1px;transition:all 0.2s;border-bottom:2px solid transparent;}
.demo-tab.active{color:#00ff88;border-bottom-color:#00ff88;background:#0d0d14;}
.demo-panel{display:none;padding:40px;}
.demo-panel.active{display:block;}
.demo-panel h3{font-family:'Syne',sans-serif;font-size:20px;color:#fff;margin-bottom:8px;}
.demo-panel p{font-size:13px;color:#6b6b8a;margin-bottom:28px;line-height:1.6;}
input,textarea{width:100%;background:#14141f;border:1px solid #1e1e2e;color:#e0e0f0;font-family:'DM Mono',monospace;font-size:13px;padding:14px;outline:none;resize:none;margin-bottom:12px;}
input:focus,textarea:focus{border-color:#00ff88;}
.demo-btn{background:#00ff88;color:#000;font-family:'Syne',sans-serif;font-size:13px;font-weight:700;padding:14px 28px;border:none;cursor:pointer;transition:background 0.2s;}
.demo-btn:hover{background:#00cc6a;}
.demo-btn:disabled{background:#1e1e2e;color:#6b6b8a;cursor:not-allowed;}
.demo-grid-2{display:grid;grid-template-columns:1fr 1fr;gap:12px;}
@media(max-width:600px){.demo-grid-2{grid-template-columns:1fr;}}
.result-box{display:none;margin-top:24px;background:#050508;border-left:3px solid #00ff88;padding:24px;}
.result-label{font-size:10px;color:#00ff88;letter-spacing:2px;margin-bottom:12px;font-family:'Syne',sans-serif;}
.result-tekst{font-size:13px;color:#c0c0d0;line-height:1.9;white-space:pre-wrap;}
.loading-txt{display:none;color:#00ff88;font-size:13px;margin-top:16px;}
.followup-plan{display:none;margin-top:16px;}
.followup-item{background:#0d0d14;border-left:2px solid #1e1e2e;padding:16px;margin-bottom:8px;transition:border-color 0.2s;}
.followup-item.active-step{border-left-color:#00ff88;}
.followup-dag{font-family:'Syne',sans-serif;font-size:11px;color:#00ff88;margin-bottom:4px;letter-spacing:1px;}
.followup-tekst{font-size:12px;color:#aaa;}

/* PROCESS */
.process{display:grid;grid-template-columns:repeat(4,1fr);gap:2px;}
@media(max-width:700px){.process{grid-template-columns:repeat(2,1fr);}}
.process-step{background:#0d0d14;padding:32px 24px;text-align:center;}
.process-num{font-family:'Syne',sans-serif;font-size:48px;font-weight:800;color:#00ff8820;margin-bottom:16px;line-height:1;}
.process-step h3{font-family:'Syne',sans-serif;font-size:14px;color:#fff;margin-bottom:8px;}
.process-step p{font-size:12px;color:#6b6b8a;line-height:1.6;}

/* TESTIMONIALS */
.testimonials{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;}
@media(max-width:700px){.testimonials{grid-template-columns:1fr;}}
.testimonial{background:#0d0d14;border:1px solid #1e1e2e;padding:32px;}
.stars{color:#00ff88;font-size:14px;margin-bottom:16px;}
.testimonial p{font-size:13px;color:#aaa;line-height:1.7;margin-bottom:20px;font-style:italic;}
.t-person{display:flex;align-items:center;gap:12px;}
.t-avatar{width:36px;height:36px;background:#1e1e2e;display:flex;align-items:center;justify-content:center;font-family:'Syne',sans-serif;font-size:13px;font-weight:700;color:#00ff88;}
.t-navn{font-family:'Syne',sans-serif;font-size:13px;color:#fff;}
.t-titel{font-size:11px;color:#6b6b8a;}

/* KONTAKT */
.kontakt-wrapper{display:grid;grid-template-columns:1fr 1fr;gap:2px;}
@media(max-width:700px){.kontakt-wrapper{grid-template-columns:1fr;}}
.kontakt-left{background:#0d0d14;padding:48px;}
.kontakt-left h3{font-family:'Syne',sans-serif;font-size:24px;color:#fff;margin-bottom:16px;}
.kontakt-left p{font-size:13px;color:#6b6b8a;line-height:1.8;margin-bottom:16px;}
.kontakt-item{display:flex;align-items:center;gap:12px;margin-bottom:16px;}
.kontakt-item span{font-size:20px;}
.kontakt-item a{font-size:13px;color:#00ff88;text-decoration:none;}
.kontakt-right{background:#0a1a12;border:1px solid #00ff8830;padding:48px;}
.kontakt-right h3{font-family:'Syne',sans-serif;font-size:20px;color:#fff;margin-bottom:24px;}
.send-btn{width:100%;background:#00ff88;color:#000;font-family:'Syne',sans-serif;font-size:14px;font-weight:700;padding:16px;border:none;cursor:pointer;transition:background 0.2s;}
.send-btn:hover{background:#00cc6a;}
.success-box{display:none;background:#050508;border:1px solid #00ff88;padding:20px;color:#00ff88;font-size:13px;margin-top:16px;text-align:center;}

/* CTA */
.cta-banner{background:#00ff88;padding:100px 24px;text-align:center;}
.cta-banner h2{font-family:'Syne',sans-serif;font-size:clamp(32px,5vw,56px);font-weight:800;color:#000;margin-bottom:16px;letter-spacing:-2px;}
.cta-banner p{font-size:15px;color:#004422;margin-bottom:40px;line-height:1.6;}
.btn-dark{background:#000;color:#00ff88;font-family:'Syne',sans-serif;font-size:14px;font-weight:700;padding:18px 48px;border:none;cursor:pointer;text-decoration:none;display:inline-block;transition:background 0.2s;}
.btn-dark:hover{background:#111;}

footer{background:#000;padding:48px 24px;border-top:1px solid #0d0d14;}
.footer-inner{max-width:1000px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:24px;}
.footer-logo{font-family:'Syne',sans-serif;font-size:20px;font-weight:800;color:#fff;}
.footer-logo span{color:#00ff88;}
.footer-links{display:flex;gap:24px;}
.footer-links a{font-size:12px;color:#6b6b8a;text-decoration:none;}
.footer-links a:hover{color:#fff;}
footer p{font-size:11px;color:#3a3a5a;}
</style>
</head>
<body>

<nav>
  <div class="nav-logo">Kasper<span>.dev</span></div>
  <div class="nav-links">
    <a href="#services">Services</a>
    <a href="#demo">Live Demo</a>
    <a href="#process">Proces</a>
    <a href="#kontakt">Kontakt</a>
    <a href="https://rpa-saas-production.up.railway.app" target="_blank" class="nav-cta">Flowmatic →</a>
  </div>
</nav>

<!-- TICKER -->
<div style="margin-top:61px;" class="ticker">
  <div class="ticker-inner">
    <span>SHOPIFY AUTOMATION</span><span>✦</span>
    <span>AI EMAILS</span><span>✦</span>
    <span>LEAD MANAGEMENT</span><span>✦</span>
    <span>WEB SCRAPING</span><span>✦</span>
    <span>EJENDOMSMÆGLER SYSTEMER</span><span>✦</span>
    <span>RAPPORT AUTOMATION</span><span>✦</span>
    <span>OUTREACH SYSTEMER</span><span>✦</span>
    <span>CUSTOM AUTOMATION</span><span>✦</span>
    <span>SHOPIFY AUTOMATION</span><span>✦</span>
    <span>AI EMAILS</span><span>✦</span>
    <span>LEAD MANAGEMENT</span><span>✦</span>
    <span>WEB SCRAPING</span><span>✦</span>
    <span>EJENDOMSMÆGLER SYSTEMER</span><span>✦</span>
    <span>RAPPORT AUTOMATION</span><span>✦</span>
    <span>OUTREACH SYSTEMER</span><span>✦</span>
    <span>CUSTOM AUTOMATION</span><span>✦</span>
  </div>
</div>

<!-- HERO -->
<div class="hero">
  <div class="hero-badge">🤖 AUTOMATION SPECIALIST — DANMARK</div>
  <h1>Jeg bygger det<br/>der <span>sparer dig</span><br/>for timer</h1>
  <p class="hero-sub">Fra Shopify rapporter til ejendomsmægler systemer og outreach automations — skræddersyede løsninger der kører mens du sover.</p>
  <div class="hero-btns">
    <a href="#demo" class="btn-primary">Se live demo →</a>
    <a href="#kontakt" class="btn-ghost">Få et tilbud</a>
  </div>
</div>

<!-- STATS -->
<div class="stats">
  <div class="stat"><div class="stat-tal" data-target="130">0</div><div class="stat-label">EMAILS SENDT AUTOMATISK</div></div>
  <div class="stat"><div class="stat-tal" data-target="5">0</div><div class="stat-label">PRODUKTER BYGGET</div></div>
  <div class="stat"><div class="stat-tal" data-target="100">0</div><div class="stat-label">% DANSK BYGGET</div></div>
  <div class="stat"><div class="stat-tal" data-target="24">0</div><div class="stat-label">TIMERS SVARTID</div></div>
</div>

<!-- SERVICES -->
<div class="section" id="services">
  <div class="section-label">HVAD JEG BYGGER</div>
  <h2>Alt fra idé til færdigt produkt</h2>
  <p class="section-sub">Ingen opgave er for stor eller for lille. Hvis det kan automatiseres — bygger jeg det.</p>

  <div class="services">
    <div class="service">
      <div class="live-badge">LIVE</div>
      <div class="service-icon">📊</div>
      <h3>Shopify Automation</h3>
      <p>Daglige rapporter, ordre alarmer og AI tak-emails til dine kunder. Sat op på 5 minutter.</p>
      <div class="service-pris">Fra 299 kr/måned</div>
      <div class="service-tags"><span class="tag">SHOPIFY</span><span class="tag">RAPPORTER</span><span class="tag">AI EMAILS</span></div>
    </div>
    <div class="service">
      <div class="live-badge">LIVE</div>
      <div class="service-icon">🏠</div>
      <h3>Ejendomsmægler System</h3>
      <p>Automatisk lead opfølgning, AI-skrevne emails og daglige salgsrapporter. Stop med at miste leads.</p>
      <div class="service-pris">Fra 2.000 kr/måned</div>
      <div class="service-tags"><span class="tag">LEADS</span><span class="tag">AI EMAILS</span><span class="tag">RAPPORTER</span></div>
    </div>
    <div class="service">
      <div class="service-icon">📧</div>
      <h3>Outreach System</h3>
      <p>Automatisk find og kontakt potentielle kunder. Scraper websites, finder emails og sender personlige AI-emails.</p>
      <div class="service-pris">Fra 1.500 kr/måned</div>
      <div class="service-tags"><span class="tag">SCRAPING</span><span class="tag">OUTREACH</span><span class="tag">AI</span></div>
    </div>
  </div>
  <div class="services-bottom" style="margin-top:2px;">
    <div class="service">
      <div class="service-icon">🔄</div>
      <h3>System Integrationer</h3>
      <p>Forbind dine eksisterende systemer — CRM, regnskab, webshop, email. Lad data flyde automatisk mellem dem uden manuel kopiering.</p>
      <div class="service-pris">Fra 3.000 kr engangs</div>
      <div class="service-tags"><span class="tag">API</span><span class="tag">CRM</span><span class="tag">INTEGRATION</span></div>
    </div>
    <div class="service">
      <div class="service-icon">⚙️</div>
      <h3>Skræddersyet Automation</h3>
      <p>Har du et problem der ikke passer ind i en standardløsning? Beskriv det — jeg bygger præcis det du har brug for.</p>
      <div class="service-pris">Pris efter aftale</div>
      <div class="service-tags"><span class="tag">CUSTOM</span><span class="tag">SKRÆDDERSYET</span><span class="tag">ALT</span></div>
    </div>
  </div>
</div>

<!-- LIVE DEMO -->
<div class="section" id="demo">
  <div class="section-label">LIVE DEMO</div>
  <h2>Se systemet i aktion</h2>
  <p class="section-sub">Prøv selv — ingen login, ingen tilmelding. Bare klik og se AI arbejde.</p>

  <div class="demo-wrapper">
    <div class="demo-tabs">
      <button class="demo-tab active" onclick="skiftTab('maegler')">🏠 Ejendomsmægler</button>
      <button class="demo-tab" onclick="skiftTab('shopify')">📊 Shopify Rapport</button>
      <button class="demo-tab" onclick="skiftTab('outreach')">📧 Outreach Email</button>
    </div>

    <!-- MÆGLER DEMO -->
    <div class="demo-panel active" id="tab-maegler">
      <h3>Automatisk lead email + opfølgningsplan</h3>
      <p>Indtast en adresse på en bolig — systemet genererer en personlig email OG en komplet opfølgningsplan automatisk.</p>
      <div class="demo-grid-2">
        <input type="text" id="m-navn" placeholder="Købers navn (fx: Mikkel Hansen)"/>
        <input type="text" id="m-bolig" placeholder="Boligens adresse (fx: Rosenvej 4, Skive)"/>
      </div>
      <div class="demo-grid-2">
        <input type="text" id="m-pris" placeholder="Pris (fx: 2.495.000 kr)"/>
        <input type="text" id="m-maegler" placeholder="Din navn som mægler"/>
      </div>
      <button class="demo-btn" id="m-btn" onclick="genererMaeglerEmail()">✨ Generer email + opfølgningsplan →</button>
      <div class="loading-txt" id="m-loading">⏳ AI genererer personlig email og opfølgningsplan...</div>
      <div class="result-box" id="m-result">
        <div class="result-label">GENERERET EMAIL — KLAR TIL AT SENDE NU</div>
        <div class="result-tekst" id="m-tekst"></div>
      </div>
      <div class="followup-plan" id="followup">
        <div style="font-family:'Syne',sans-serif;font-size:13px;color:#fff;margin:24px 0 12px;font-weight:700;">AUTOMATISK OPFØLGNINGSPLAN</div>
        <div class="followup-item active-step">
          <div class="followup-dag">DAG 0 — NU</div>
          <div class="followup-tekst">Første email sendes automatisk med det samme</div>
        </div>
        <div class="followup-item">
          <div class="followup-dag">DAG 2</div>
          <div class="followup-tekst">Blød opfølgning — "Har du haft tid til at kigge på boligen?"</div>
        </div>
        <div class="followup-item">
          <div class="followup-dag">DAG 5</div>
          <div class="followup-tekst">Tilbud om visning — AI finder ledige tider og foreslår dem</div>
        </div>
        <div class="followup-item">
          <div class="followup-dag">DAG 10</div>
          <div class="followup-tekst">Sidste opfølgning — lignende boliger i samme prisklasse</div>
        </div>
        <div class="followup-item">
          <div class="followup-dag">DAG 30</div>
          <div class="followup-tekst">Markedsopdatering — "Priserne i dit område er steget X%"</div>
        </div>
      </div>
    </div>

    <!-- SHOPIFY DEMO -->
    <div class="demo-panel" id="tab-shopify">
      <h3>AI-genereret daglig rapport</h3>
      <p>Se hvordan din daglige Shopify rapport ser ud. Indtast nogle tal og AI laver en professionel analyse.</p>
      <div class="demo-grid-2">
        <input type="number" id="s-omsaetning" placeholder="Gårsdagens omsætning (kr)"/>
        <input type="number" id="s-ordrer" placeholder="Antal ordrer"/>
      </div>
      <div class="demo-grid-2">
        <input type="number" id="s-nye-kunder" placeholder="Nye kunder"/>
        <input type="text" id="s-top-produkt" placeholder="Bedst sælgende produkt"/>
      </div>
      <button class="demo-btn" id="s-btn" onclick="genererRapport()">📊 Generer AI rapport →</button>
      <div class="loading-txt" id="s-loading">⏳ AI analyserer dine tal...</div>
      <div class="result-box" id="s-result">
        <div class="result-label">DIN DAGLIGE RAPPORT — SENDES KL. 8 HVER MORGEN</div>
        <div class="result-tekst" id="s-tekst"></div>
      </div>
    </div>

    <!-- OUTREACH DEMO -->
    <div class="demo-panel" id="tab-outreach">
      <h3>AI-personlig kold outreach email</h3>
      <p>Systemet finder automatisk emails på websites og sender personlige AI-emails. Her kan du se hvad en typisk email ser ud.</p>
      <div class="demo-grid-2">
        <input type="text" id="o-virksomhed" placeholder="Virksomhedsnavn (fx: Hansen El A/S)"/>
        <input type="text" id="o-branche" placeholder="Branche (fx: elektriker)"/>
      </div>
      <input type="text" id="o-problem" placeholder="Hvad vil du tilbyde dem? (fx: automatiske fakturaer)"/>
      <button class="demo-btn" id="o-btn" onclick="genererOutreach()">📧 Generer outreach email →</button>
      <div class="loading-txt" id="o-loading">⏳ AI skriver personlig outreach email...</div>
      <div class="result-box" id="o-result">
        <div class="result-label">GENERERET OUTREACH EMAIL</div>
        <div class="result-tekst" id="o-tekst"></div>
      </div>
    </div>
  </div>
</div>

<!-- PROCES -->
<div class="section" id="process">
  <div class="section-label">SÅDAN ARBEJDER JEG</div>
  <h2>Fra problem til løsning</h2>
  <p class="section-sub">Ingen lange kontrakter eller komplicerede processer.</p>
  <div class="process">
    <div class="process-step">
      <div class="process-num">01</div>
      <h3>Du beskriver problemet</h3>
      <p>Fortæl mig hvad du bruger for meget tid på. Ingen teknisk viden nødvendig.</p>
    </div>
    <div class="process-step">
      <div class="process-num">02</div>
      <h3>Jeg laver et forslag</h3>
      <p>Inden for 24 timer sender jeg et konkret forslag med pris og tidslinje.</p>
    </div>
    <div class="process-step">
      <div class="process-num">03</div>
      <h3>Vi bygger det</h3>
      <p>De fleste løsninger er færdige inden for 1-5 dage. Du godkender undervejs.</p>
    </div>
    <div class="process-step">
      <div class="process-num">04</div>
      <h3>Det kører selv</h3>
      <p>Jeg sætter det op, tester det og sikrer at det virker. Du sidder tilbage med mere tid.</p>
    </div>
  </div>
</div>

<!-- TESTIMONIALS -->
<div class="section">
  <div class="section-label">HVAD FOLK SIGER</div>
  <h2>Resultater der taler</h2>
  <p class="section-sub">Fra butiksejere til virksomheder — automation giver resultater.</p>
  <div class="testimonials">
    <div class="testimonial">
      <div class="stars">★★★★★</div>
      <p>"Jeg brugte 30 minutter om morgenen på at tjekke ordrer. Nu får jeg det hele i én email kl. 8. Fantastisk."</p>
      <div class="t-person"><div class="t-avatar">MK</div><div><div class="t-navn">Mette K.</div><div class="t-titel">Ejer, webshop</div></div></div>
    </div>
    <div class="testimonial">
      <div class="stars">★★★★★</div>
      <p>"Vores mæglere brugte timer på at følge op på leads manuelt. Nu sker det automatisk og vi mister ingen."</p>
      <div class="t-person"><div class="t-avatar">TH</div><div><div class="t-navn">Thomas H.</div><div class="t-titel">Mæglerejer</div></div></div>
    </div>
    <div class="testimonial">
      <div class="stars">★★★★★</div>
      <p>"Vi sendte 200 personlige emails på én dag uden at røre en finger. 12 nye kunder den uge."</p>
      <div class="t-person"><div class="t-avatar">SL</div><div><div class="t-navn">Sara L.</div><div class="t-titel">Marketing chef</div></div></div>
    </div>
  </div>
</div>

<!-- KONTAKT -->
<div class="section" id="kontakt">
  <div class="section-label">KOM I GANG</div>
  <h2>Hvad vil du automatisere?</h2>
  <p class="section-sub">Beskriv dit problem — jeg vender tilbage inden for 24 timer med et konkret forslag.</p>
  <div class="kontakt-wrapper">
    <div class="kontakt-left">
      <h3>Lad os snakke</h3>
      <p>Jeg er dansker og bygger løsninger til danske virksomheder. Ingen lange kontrakter, ingen binding — bare resultater.</p>
      <p>De fleste løsninger er færdige inden for 3-5 dage.</p>
      <div style="margin-top:32px;">
        <div class="kontakt-item"><span>📧</span><a href="mailto:kaspervedel.work@gmail.com">kaspervedel.work@gmail.com</a></div>
        <div class="kontakt-item"><span>💼</span><a href="https://linkedin.com/in/kasper-vedel-954505396" target="_blank">LinkedIn</a></div>
        <div class="kontakt-item"><span>🚀</span><a href="https://rpa-saas-production.up.railway.app" target="_blank">Flowmatic — mit færdige produkt</a></div>
      </div>
    </div>
    <div class="kontakt-right">
      <h3>Beskriv dit problem</h3>
      <input type="text" id="k-navn" placeholder="Dit navn"/>
      <input type="email" id="k-email" placeholder="Din email"/>
      <input type="text" id="k-virksomhed" placeholder="Din virksomhed"/>
      <textarea id="k-besked" rows="4" placeholder="Hvad bruger du for meget tid på? Beskriv så konkret som muligt..."></textarea>
      <button class="send-btn" onclick="sendKontakt()">Send besked →</button>
      <div class="success-box" id="kontakt-success">✅ Besked modtaget! Jeg vender tilbage inden for 24 timer.</div>
    </div>
  </div>
</div>

<div class="cta-banner">
  <h2>Klar til at spare<br/>tid fra i morgen?</h2>
  <p>Se Flowmatic — mit færdige produkt til Shopify butiksejere. Klar til brug i dag.</p>
  <a href="https://rpa-saas-production.up.railway.app" target="_blank" class="btn-dark">Se Flowmatic →</a>
</div>

<footer>
  <div class="footer-inner">
    <div>
      <div class="footer-logo">Kasper<span>.dev</span></div>
      <p style="margin-top:8px;">Automation Specialist — Danmark 🇩🇰</p>
    </div>
    <div class="footer-links">
      <a href="#services">Services</a>
      <a href="#demo">Demo</a>
      <a href="#kontakt">Kontakt</a>
      <a href="https://rpa-saas-production.up.railway.app" target="_blank">Flowmatic</a>
    </div>
  </div>
</footer>

<script>
function skiftTab(tab) {
  document.querySelectorAll('.demo-tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.demo-panel').forEach(p => p.classList.remove('active'));
  event.target.classList.add('active');
  document.getElementById('tab-' + tab).classList.add('active');
}

async function genererMaeglerEmail() {
  const navn = document.getElementById('m-navn').value;
  const bolig = document.getElementById('m-bolig').value;
  const pris = document.getElementById('m-pris').value;
  const maegler = document.getElementById('m-maegler').value;
  if (!navn || !bolig) { alert('Udfyld navn og bolig!'); return; }
  document.getElementById('m-btn').disabled = true;
  document.getElementById('m-loading').style.display = 'block';
  document.getElementById('m-result').style.display = 'none';
  document.getElementById('followup').style.display = 'none';
  const res = await fetch('/generer-maegler-email', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({navn, bolig, pris, maegler})
  });
  const data = await res.json();
  document.getElementById('m-loading').style.display = 'none';
  document.getElementById('m-btn').disabled = false;
  if (data.email) {
    document.getElementById('m-tekst').textContent = data.email;
    document.getElementById('m-result').style.display = 'block';
    document.getElementById('followup').style.display = 'block';
  }
}

async function genererRapport() {
  const omsaetning = document.getElementById('s-omsaetning').value;
  const ordrer = document.getElementById('s-ordrer').value;
  const nyeKunder = document.getElementById('s-nye-kunder').value;
  const topProdukt = document.getElementById('s-top-produkt').value;
  if (!omsaetning || !ordrer) { alert('Udfyld omsætning og ordrer!'); return; }
  document.getElementById('s-btn').disabled = true;
  document.getElementById('s-loading').style.display = 'block';
  document.getElementById('s-result').style.display = 'none';
  const res = await fetch('/generer-rapport', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({omsaetning, ordrer, nyeKunder, topProdukt})
  });
  const data = await res.json();
  document.getElementById('s-loading').style.display = 'none';
  document.getElementById('s-btn').disabled = false;
  if (data.rapport) {
    document.getElementById('s-tekst').textContent = data.rapport;
    document.getElementById('s-result').style.display = 'block';
  }
}

async function genererOutreach() {
  const virksomhed = document.getElementById('o-virksomhed').value;
  const branche = document.getElementById('o-branche').value;
  const problem = document.getElementById('o-problem').value;
  if (!virksomhed || !branche) { alert('Udfyld virksomhed og branche!'); return; }
  document.getElementById('o-btn').disabled = true;
  document.getElementById('o-loading').style.display = 'block';
  document.getElementById('o-result').style.display = 'none';
  const res = await fetch('/generer-outreach', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({virksomhed, branche, problem})
  });
  const data = await res.json();
  document.getElementById('o-loading').style.display = 'none';
  document.getElementById('o-btn').disabled = false;
  if (data.email) {
    document.getElementById('o-tekst').textContent = data.email;
    document.getElementById('o-result').style.display = 'block';
  }
}

async function sendKontakt() {
  const navn = document.getElementById('k-navn').value;
  const email = document.getElementById('k-email').value;
  const virksomhed = document.getElementById('k-virksomhed').value;
  const besked = document.getElementById('k-besked').value;
  if (!navn || !email || !besked) { alert('Udfyld navn, email og besked!'); return; }
  const res = await fetch('/kontakt', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({navn, email, virksomhed, besked})
  });
  const data = await res.json();
  if (data.success) {
    document.getElementById('kontakt-success').style.display = 'block';
    document.getElementById('k-navn').value = '';
    document.getElementById('k-email').value = '';
    document.getElementById('k-virksomhed').value = '';
    document.getElementById('k-besked').value = '';
  }
}

// Tæl op animation
function countUp(el, target) {
  let count = 0;
  const step = Math.ceil(target / 60);
  const timer = setInterval(() => {
    count += step;
    if (count >= target) { count = target; clearInterval(timer); }
    el.textContent = count + (el.dataset.target == '100' ? '%' : '+');
  }, 30);
}
const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.querySelectorAll('[data-target]').forEach(el => countUp(el, parseInt(el.dataset.target)));
      observer.unobserve(e.target);
    }
  });
});
const statsEl = document.querySelector('.stats');
if (statsEl) observer.observe(statsEl);
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(SIDE)

@app.route('/generer-maegler-email', methods=['POST'])
def generer_maegler_email():
    data = request.json
    navn = data.get('navn', '')
    bolig = data.get('bolig', '')
    pris = data.get('pris', '')
    maegler = data.get('maegler', 'din mægler')
    try:
        client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=500,
            messages=[{
                "role": "user",
                "content": f"""Skriv en kort professionel opfølgnings-email på dansk fra ejendomsmægler til potentiel køber.

Mægler: {maegler}
Køber: {navn}
Bolig: {bolig}
Pris: {pris}

Regler:
- Max 120 ord
- Venlig og professionel
- Nævn boligen specifikt
- Tilbyd visning
- KUN emailen — ingen forklaringer
- Start med "Hej {navn},"
- Slut med mæglerens navn og "EDC Skive\nTlf: XXXX XXXX" """
            }]
        )
        return jsonify({'email': message.content[0].text})
    except Exception as e:
        return jsonify({'email': f'Fejl: {str(e)}'})

@app.route('/generer-rapport', methods=['POST'])
def generer_rapport():
    data = request.json
    omsaetning = data.get('omsaetning', 0)
    ordrer = data.get('ordrer', 0)
    nye_kunder = data.get('nyeKunder', 0)
    top_produkt = data.get('topProdukt', '')
    try:
        client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=400,
            messages=[{
                "role": "user",
                "content": f"""Skriv en kort daglig Shopify rapport på dansk til en butiksejer.

Data fra i går:
- Omsætning: {omsaetning} kr
- Antal ordrer: {ordrer}
- Nye kunder: {nye_kunder}
- Bedst sælgende produkt: {top_produkt}

Format:
- Start med "God morgen! 🌅 Her er din rapport fra i går:"
- Opsummer tallene kort
- Giv 1-2 konkrete observationer
- Slut med én kort anbefaling
- Max 100 ord
- KUN rapporten"""
            }]
        )
        return jsonify({'rapport': message.content[0].text})
    except Exception as e:
        return jsonify({'rapport': f'Fejl: {str(e)}'})

@app.route('/generer-outreach', methods=['POST'])
def generer_outreach():
    data = request.json
    virksomhed = data.get('virksomhed', '')
    branche = data.get('branche', '')
    problem = data.get('problem', '')
    try:
        client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=400,
            messages=[{
                "role": "user",
                "content": f"""Skriv en kort kold outreach email på dansk.

Virksomhed: {virksomhed}
Branche: {branche}
Hvad vi tilbyder: {problem}
Afsender: Kasper Vedel, automation specialist

Regler:
- Max 100 ord
- Personlig og direkte
- Fokus på deres problem ikke vores produkt
- Slut med et simpelt spørgsmål
- KUN emailen"""
            }]
        )
        return jsonify({'email': message.content[0].text})
    except Exception as e:
        return jsonify({'email': f'Fejl: {str(e)}'})

@app.route('/kontakt', methods=['POST'])
def kontakt():
    data = request.json
    navn = data.get('navn', '')
    email = data.get('email', '')
    virksomhed = data.get('virksomhed', '')
    besked = data.get('besked', '')
    try:
        msg = MIMEMultipart()
        msg['From'] = GMAIL
        msg['To'] = GMAIL
        msg['Subject'] = f"🚀 Ny henvendelse fra {navn} — {virksomhed}"
        body = f"""Ny henvendelse fra din portfolio side!

Navn: {navn}
Email: {email}
Virksomhed: {virksomhed}

Besked:
{besked}

Svar inden 24 timer!
"""
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL, GMAIL_APP_KODE)
        server.send_message(msg)
        server.quit()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)