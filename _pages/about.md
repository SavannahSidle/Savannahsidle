---
layout: portfolio-shell
permalink: /
title: "Human–Computer Interaction"
description: "Human–Computer Interaction research in human–AI interaction, trust, privacy, accessibility, and usable security."
redirect_from:
  - /about/
  - /about.html
---
<header class="home-intro">
  <p class="eyebrow">Ottawa, Ontario</p>
  <h1>Savannah Sidle</h1>
  <p class="discipline">Human–Computer Interaction</p>
  <p class="lede">Research and design focused on human–AI interaction, trust, accessibility, and usable security.</p>
</header>

<section class="index-section" aria-labelledby="research-title">
  <div class="section-label"><h2 id="research-title">Selected research</h2></div>
  <div class="index-list">
    {% assign ids = "trust,privacy,eai,bci" | split: "," %}
    {% for id in ids %}
      {% assign item = site.data.portfolio_work | where: "id", id | first %}
      {% include portfolio/entry.html %}
    {% endfor %}
  </div>
</section>

<section class="index-section" aria-labelledby="projects-title">
  <div class="section-label"><h2 id="projects-title">Applied projects</h2></div>
  <div class="index-list">
    {% assign item = site.data.portfolio_work | where: "id", "eztv" | first %}
    {% include portfolio/entry.html %}
  </div>
</section>

<section class="index-section" aria-labelledby="education-title">
  <div class="section-label"><h2 id="education-title">Education</h2></div>
  <div class="index-list">
    <article class="index-entry"><p class="entry-meta">Carleton University</p><h3>Master of Human–Computer Interaction</h3><p>Thesis · <em>User Trust of Adaptive Self-Aware Interfaces</em></p></article>
    <article class="index-entry"><p class="entry-meta">Memorial University of Newfoundland</p><h3>Bachelor of Arts in Psychology</h3><p>Minor in Social/Cultural Studies</p></article>
    <a class="inline-link" href="{{ '/cv/' | relative_url }}">Education and professional background →</a>
  </div>
</section>
