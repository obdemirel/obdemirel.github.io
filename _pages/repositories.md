---
layout: page
permalink: /repositories/
title: Code
description: Open-source code for MRI reconstruction, including implementations of published methods.
nav: true
nav_order: 3
---

<ul class="rows wide">
  {% for repo in site.data.repositories.github_repos %}
    <li>
      <h3><a href="https://github.com/{{ repo.name }}">{{ repo.title }}</a></h3>
      <p class="sub">{{ repo.description }} {{ repo.language }}.</p>
    </li>
  {% endfor %}
</ul>

<p class="mt-4">More on <a href="https://github.com/{{ site.github_username }}">my GitHub profile</a>.</p>
