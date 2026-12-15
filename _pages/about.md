---
layout: splash
permalink: /
title: "Savannah Sidle | Human–AI Interaction, Trust, and Accessible Design"
description: "Human–computer interaction, accessible design, research, and digital product development."
author_profile: false
redirect_from:
  - /about/
  - /about.html
---

<style>
  .sidle-home {
    --ink: #173448;
    --muted: #426073;
    --line: #cbdde4;
    --panel: #f1f7f8;
    --paper: #fff;
    --accent: #126b68;
    max-width: 72rem;
    margin: clamp(1.25rem, 4vw, 3rem) auto;
    display: grid;
    gap: clamp(1rem, 2.5vw, 2rem);
    color: var(--ink);
  }
  .sidle-home * { box-sizing: border-box; min-width: 0; }
  .sidle-home h1, .sidle-home h2, .sidle-home p { margin: 0; }
  .sidle-home h1, .sidle-home h2 { color: inherit; }
  .sidle-home .home-hero {
    position: relative;
    isolation: isolate;
    overflow: hidden;
    padding: clamp(1.75rem, 5.5vw, 5rem);
    border-radius: 1.4rem;
    color: #fff;
    background: radial-gradient(ellipse at 100% 0%, #287776 0%, transparent 44%),
      linear-gradient(120deg, #112b40, #17475a);
  }
  .sidle-home .home-hero::after {
    content: "";
    position: absolute;
    z-index: -1;
    width: 24rem;
    height: 24rem;
    right: -10rem;
    bottom: -15rem;
    border: 1px solid #9acfc8;
    border-radius: 50%;
    box-shadow: 0 0 0 2rem #ffffff0c, 0 0 0 4rem #ffffff0c, 0 0 0 6rem #ffffff0c;
    pointer-events: none;
  }
  .sidle-home .home-kicker {
    color: #bce8df;
    font-size: .77rem;
    font-weight: 750;
    letter-spacing: .12em;
    line-height: 1.6;
    text-transform: uppercase;
    margin-bottom: 1.15rem;
  }
  .sidle-home h1 {
    max-width: 52rem;
    font-size: clamp(2.15rem, 5.8vw, 4.8rem);
    line-height: 1.08;
    letter-spacing: -.045em;
    overflow-wrap: break-word;
  }
  .sidle-home .home-practice, .sidle-home .home-advocacy, .sidle-home .home-contact {
    border-radius: 1.25rem;
    padding: clamp(1.5rem, 4vw, 3rem);
  }
  .sidle-home .home-practice {
    background: var(--panel);
    border: 1px solid var(--line);
  }
  .sidle-home .home-section-title {
    font-size: clamp(1.5rem, 3vw, 2.25rem);
    line-height: 1.2;
    letter-spacing: -.035em;
    margin-bottom: 1.15rem;
  }
  .sidle-home .practice-list {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 15rem), 1fr));
    gap: .75rem;
    padding: 0;
    margin: 0;
    list-style: none;
  }
  .sidle-home .practice-list li {
    display: flex;
    align-items: center;
    gap: .8rem;
    padding: 1rem 1.1rem;
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: .8rem;
    color: var(--ink);
    font-weight: 650;
    line-height: 1.4;
  }
  .sidle-home .practice-list li::before {
    content: "";
    width: .65rem;
    height: .65rem;
    flex: 0 0 .65rem;
    border-radius: 50%;
    background: #21857c;
    box-shadow: 0 0 0 .25rem #21857c20;
  }
  .sidle-home .home-advocacy {
    background: #f7f1e5;
    border: 1px solid #e1d4b9;
    color: #433a2c;
  }
  .sidle-home .section-kicker {
    color: #74541d;
    font-size: .78rem;
    font-weight: 750;
    text-transform: uppercase;
    letter-spacing: .13em;
    margin-bottom: .55rem;
  }
  .sidle-home .home-advocacy p:not(.section-kicker),
  .sidle-home .home-contact p {
    max-width: 48rem;
    line-height: 1.65;
    margin-bottom: 1.15rem;
  }
  .sidle-home .home-contact {
    background: var(--paper);
    border: 1px solid var(--line);
  }
  .sidle-home .home-actions {
    display: flex;
    flex-wrap: wrap;
    gap: .75rem;
    align-items: center;
  }
  .sidle-home a.home-button {
    display: inline-block;
    padding: .8rem 1.15rem;
    border-radius: .65rem;
    border: 1px solid #126b68;
    background: #126b68;
    color: white;
    text-decoration: none;
    font-weight: 700;
    line-height: 1.4;
    white-space: normal;
  }
  .sidle-home a.home-button:hover { background: #0d5552; color: white; }
  .sidle-home a.home-secondary {
    background: transparent;
    color: var(--accent);
    border-color: var(--line);
  }
  .sidle-home a.home-secondary:hover { background: var(--panel); color: var(--ink); }
  .sidle-home a:focus-visible { outline: 3px solid #21857c; outline-offset: 3px; }
  html[data-theme="dark"] .sidle-home {
    --ink: #e5f0f3;
    --muted: #b6cbd3;
    --line: #3b5664;
    --panel: #203541;
    --paper: #172934;
    --accent: #9adbd1;
  }
  html[data-theme="dark"] .sidle-home .home-advocacy {
    background: #342e23;
    border-color: #635338;
    color: #f3e8d2;
  }
  html[data-theme="dark"] .sidle-home .section-kicker { color: #e7c995; }
</style>

<div class="sidle-home">
  <section class="home-hero" aria-labelledby="landing-title">
    <p class="home-kicker">Human–Computer Interaction · Ottawa, Canada · Working worldwide</p>
    <h1 id="landing-title">Human–AI interaction, trust, and accessible design.</h1>
  </section>

  <section class="home-practice" aria-labelledby="practice-title">
    <h2 class="home-section-title" id="practice-title">Areas of practice</h2>
    <ul class="practice-list">
      <li>Human–AI interaction</li>
      <li>Trust, privacy, and agency</li>
      <li>Usability and accessibility</li>
      <li>Research and evaluation</li>
      <li>Product development and prototyping</li>
      <li>Website design and development</li>
    </ul>
  </section>

  <section class="home-advocacy" aria-labelledby="advocacy-title">
    <p class="section-kicker">Current advocacy</p>
    <h2 class="home-section-title" id="advocacy-title">Better care for younger people living in long-term care.</h2>
    <p>I’m advocating for appropriate staffing, rehabilitation, supervised mobility, and care that recognizes the needs of people living with early-onset dementia.</p>
    <a class="home-button home-secondary" href="https://www.change.org/BetterCare">Read the campaign ↗</a>
  </section>

  <section class="home-contact" aria-labelledby="contact-title">
    <h2 class="home-section-title" id="contact-title">Have a question or a project?</h2>
    <p>Tell me what you’re trying to make better.</p>
    <div class="home-actions">
      <a class="home-button" href="mailto:Sidle@hotmail.ca?subject=Project%20inquiry">Email Savannah</a>
      <a class="home-button home-secondary" href="mailto:Sidle@hotmail.ca?subject=Professional%20profile%20request">Request professional profile</a>
    </div>
  </section>
</div>
