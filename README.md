# Clement Portfolio Website

A personal portfolio website built with Django. It includes sections for your introduction, achievements, projects, skills, and contact links.

## Run locally

```powershell
.\.venv\Scripts\python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.

## Edit your content

Update your name, bio, achievements, projects, skills, email, LinkedIn, and GitHub links in:

```text
portfolio/content.py
```

Replace the hero image at:

```text
static/img/portfolio-hero.png
```

## Use your domain

When you deploy, set these environment variables on your hosting provider:

```text
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=your-long-random-secret-key
DJANGO_ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

Then point your domain DNS records to your hosting provider. The exact DNS values depend on where you host the site.
