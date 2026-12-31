---
layout: page
title: Projects
permalink: /projects/
description: Foundation models, deep learning reconstruction and fast imaging methods for MRI.
nav: true
nav_order: 1
display_categories: [cardiac AI, image reconstruction, earlier work]
---

{% for category in page.display_categories %}
<section class="project-group">
  <h2>{{ category | capitalize | replace: 'Cardiac ai', 'Cardiac AI' }}</h2>
  <ul class="project-grid">
    {% assign projects = site.projects | where: 'category', category | sort: 'importance' %}
    {% for project in projects %}
      <li>
        <a href="{{ project.url | relative_url }}">
          {% if project.sketch %}{% include sketches/{{ project.sketch }}.svg %}{% endif %}
          <h3>{{ project.title }}</h3>
        </a>
        <p>{{ project.description }}</p>
        {% if project.award %}<p class="project-award">{{ project.award }}</p>{% endif %}
      </li>
    {% endfor %}
  </ul>
</section>
{% endfor %}
