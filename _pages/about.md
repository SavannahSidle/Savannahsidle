---
layout: portfolio-shell
permalink: /
title: "HCI, Human–AI Interaction and Accessible Design"
description: "Savannah Sidle is an Ottawa-based HCI researcher, designer and developer working on trust, privacy, accessibility and digital products."
redirect_from:
  - /about/
  - /about.html
---
<div class="hero">
  <div class="hero-copy">
    <p class="eyebrow">Human–Computer Interaction <span class="eyebrow-divider">/</span> Ottawa, Canada</p>
    <h1>I'm Savannah Sidle.</h1>
    <p class="hero-heading">I research and design the human side of technology.</p>
    <p class="lede">My work connects human–AI interaction, trust, privacy, and accessibility with practical research, prototyping, and digital development.</p>
    <div class="actions">
      <a class="button" href="#selected-work">Explore selected work <span aria-hidden="true">↓</span></a>
      <a class="button button-secondary" href="{{ '/contact/' | relative_url }}">Contact &amp; CV requests</a>
    </div>
  </div>
  <figure class="portrait">
    <div class="portrait-placeholder" role="img" aria-label="Temporary portrait placeholder">
      <span class="monogram" aria-hidden="true">SS</span>
      <span class="portrait-label" aria-hidden="true">Portrait to be added</span>
    </div>
    <figcaption>Professional portrait placeholder</figcaption>
  </figure>
</div>
<section class="section" id="selected-work" aria-labelledby="work-title">
  <div class="section-heading">
    <div><p class="eyebrow">Portfolio</p><h2 id="work-title">Selected work</h2></div>
    <a class="text-link" href="{{ '/projects/' | relative_url }}">All selected projects <span aria-hidden="true">↗</span></a>
  </div>
  <div class="card-grid">
    {% for item in site.data.portfolio_work %}{% if item.featured %}{% include portfolio/card.html %}{% endif %}{% endfor %}
  </div>
</section>
<section class="section practice" aria-labelledby="practice-title">
  <div><p class="eyebrow">Areas of practice</p><h2 id="practice-title">Research to implementation</h2></div>
  <ul class="practice-list">
    <li>Human–AI interaction and trust</li><li>Privacy and usable security</li>
    <li>Accessibility and human factors</li><li>Research and evaluation</li>
    <li>Product design and prototyping</li><li>Web development</li>
  </ul>
  <a class="text-link" href="{{ '/research/' | relative_url }}">Explore research <span aria-hidden="true">↗</span></a>
</section>
<section class="studio-note" aria-labelledby="studio-title">
  <div><p class="eyebrow">Digital studio</p><h2 id="studio-title">MICA Digital</h2>
  <p>I also run MICA Digital, my Indigenous-owned studio for websites and digital experiences for Canadian businesses.</p></div>
  <a class="button button-secondary" href="https://micadigital.ca/">Visit MICA Digital <span aria-hidden="true">↗</span></a>
</section>
<section class="advocacy">
  <p class="eyebrow">Current advocacy</p>
  <h2>Better care for younger people in long-term care</h2>
  <p>I advocate for appropriate staffing, rehabilitation, supervised mobility, and care for people living with early-onset dementia.</p>
  <a class="text-link" href="https://www.change.org/BetterCare">Read the campaign <span aria-hidden="true">↗</span></a>
</section>
