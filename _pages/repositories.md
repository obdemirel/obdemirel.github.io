---
layout: page
permalink: /repositories/
title: repositories
description: Open-source code for MRI reconstruction, including implementations of published methods.
nav: true
nav_order: 4
---

<div class="projects">
  <div class="row row-cols-1 row-cols-md-2">
    {% for repo in site.data.repositories.github_repos %}
      <div class="col mb-4">
        <a href="https://github.com/{{ repo.name }}">
          <div class="card h-100 hoverable">
            <div class="card-body">
              <h2 class="card-title">{{ repo.title }}</h2>
              <p class="card-text">{{ repo.description }}</p>
              <p class="card-text"><i class="fa-brands fa-github"></i> {{ repo.language }}</p>
            </div>
          </div>
        </a>
      </div>
    {% endfor %}
  </div>
</div>

More on [my GitHub profile](https://github.com/{{ site.github_username }}).
