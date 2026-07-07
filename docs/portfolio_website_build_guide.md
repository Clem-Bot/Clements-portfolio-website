# Clement's Django Portfolio Website Build Guide

## Purpose of This Document

This guide explains, in detail, how the Django portfolio website was built, what each important file does, how you can edit the website, how to run it locally, and what you should do next to connect it to your domain name and publish it online.

The website was created as a personal portfolio for Clement. Its purpose is to present who you are, what you can do, the achievements you are proud of, your selected projects, and your contact links in a professional way.

The current version is intentionally built in a simple but expandable structure. That means it works now, but it is also easy to improve later with a database, admin dashboard, contact form, blog, project pages, or deployment to a live hosting provider.

## Final Result

The project is a Django website with:

- A professional homepage.
- A hero section with your name, role, introduction, and call-to-action buttons.
- A statistics/highlights section.
- An About section.
- A professional focus section.
- An Achievements section.
- A Projects section.
- A Contact section.
- A responsive design that works on desktop, tablet, and mobile.
- Editable portfolio content stored in one file.
- A generated hero image stored inside the project.
- Basic Django tests to confirm the homepage loads.

## Technology Used

The website uses the following technologies:

- Python: the programming language used to run Django.
- Django: the web framework used to structure the site.
- HTML: the markup used to define the page content.
- CSS: the styling used to make the site look professional.
- SQLite: the default local database created by Django.
- Django templates: the system used to combine Python data with HTML.
- Static files: the system used for CSS and images.

## Project Folder Location

The project was built in this folder:

```text
C:\Users\damil\OneDrive\Documents\Clement's Portfolio website
```

This is the main workspace folder. All project files live inside it.

## Step 1: Checking the Workspace

The first thing done was to inspect the folder to see whether an existing project already existed.

The folder was empty and was not a Git repository at the start. That meant the portfolio could be created from a clean Django setup without needing to preserve existing application code.

The checks included:

```powershell
Get-ChildItem -Force
git status --short
rg --files
```

The result showed:

- No existing Django files.
- No existing source files.
- No existing Git repository setup.
- A clean location for building the portfolio.

## Step 2: Checking Python and Django

Python was available on the machine:

```text
Python 3.14.4
```

Django was not installed globally, so a virtual environment was created for the project.

Using a virtual environment is important because it keeps this website's Python packages separate from other Python projects on the computer.

## Step 3: Creating the Virtual Environment

A virtual environment was created using:

```powershell
python -m venv .venv
```

This created a folder called:

```text
.venv
```

The `.venv` folder contains a private Python installation for the project. Any packages installed into it belong only to this project.

## Step 4: Installing Django

Django was installed into the virtual environment using:

```powershell
.\.venv\Scripts\python -m pip install "Django>=5.2,<6.0"
```

The installed Django version was:

```text
Django 5.2.15
```

The package requirement was also saved in:

```text
requirements.txt
```

The file contains:

```text
Django>=5.2,<6.0
```

This means that if the project is moved to another computer or server, the dependencies can be installed again with:

```powershell
.\.venv\Scripts\python -m pip install -r requirements.txt
```

## Step 5: Creating the Django Project

The Django project was created with:

```powershell
.\.venv\Scripts\django-admin startproject config .
```

This created the main Django configuration files.

The important files are:

```text
manage.py
config/settings.py
config/urls.py
config/asgi.py
config/wsgi.py
```

### What manage.py Does

`manage.py` is the command-line entry point for the Django project.

You use it to:

- Run the development server.
- Run tests.
- Apply database migrations.
- Create an admin user.
- Run Django management commands.

Common examples:

```powershell
.\.venv\Scripts\python manage.py runserver
.\.venv\Scripts\python manage.py test
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py createsuperuser
```

### What config/settings.py Does

`config/settings.py` controls the main project settings.

It includes:

- Installed Django apps.
- Database settings.
- Template settings.
- Static file settings.
- Security settings.
- Allowed host/domain settings.

### What config/urls.py Does

`config/urls.py` controls the main website routing.

It decides which app handles each URL.

The homepage route was connected to the portfolio app.

## Step 6: Creating the Portfolio App

A Django app called `portfolio` was created with:

```powershell
.\.venv\Scripts\python manage.py startapp portfolio
```

This created:

```text
portfolio/admin.py
portfolio/apps.py
portfolio/models.py
portfolio/tests.py
portfolio/views.py
portfolio/migrations/
```

In Django, a project can contain multiple apps. For example, a larger website might eventually have:

- A portfolio app.
- A blog app.
- A contact app.
- A projects app.

For this first version, one `portfolio` app is enough.

## Step 7: Registering the Portfolio App

The app was added to `INSTALLED_APPS` inside `config/settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portfolio',
]
```

This tells Django that the `portfolio` app is part of the project.

## Step 8: Setting Up Static Files

Static files are files that do not change dynamically on each request. In this project, they include:

- CSS files.
- Images.

The following folders were created:

```text
static/css/
static/img/
```

The main CSS file is:

```text
static/css/site.css
```

The hero image is:

```text
static/img/portfolio-hero.png
```

In `config/settings.py`, static files were configured with:

```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

### Why STATICFILES_DIRS Matters

`STATICFILES_DIRS` tells Django where to look for static files during development.

Because the CSS and image files live in the top-level `static` folder, Django needs this setting.

### Why STATIC_ROOT Matters

`STATIC_ROOT` is used during deployment.

When you deploy the site, you run:

```powershell
.\.venv\Scripts\python manage.py collectstatic
```

Django then collects all static files into the `staticfiles` folder so the hosting provider can serve them efficiently.

## Step 9: Generating and Adding the Hero Image

A professional abstract workspace hero image was generated for the homepage.

The image was copied into the project at:

```text
static/img/portfolio-hero.png
```

This makes the project self-contained. The website does not depend on an external image URL for the hero section.

The current image is intentionally abstract and professional. It can be replaced later with:

- A professional headshot.
- A real workspace image.
- A project screenshot collage.
- A custom brand image.

To replace it, save a new image with the same filename:

```text
static/img/portfolio-hero.png
```

If you keep the same file name, the template does not need to change.

## Step 10: Creating Editable Portfolio Content

The file:

```text
portfolio/content.py
```

was created to hold the portfolio text and data.

This file contains a Python dictionary called:

```python
PORTFOLIO
```

The website pulls content from this dictionary and displays it on the homepage.

This approach was chosen because it is simple and easy to edit. You do not need to create database records or use the Django admin yet.

### Main Fields in content.py

The content file currently includes:

- `name`
- `role`
- `intro`
- `location`
- `email`
- `linkedin_url`
- `github_url`
- `availability`
- `highlights`
- `about`
- `focus_areas`
- `achievements`
- `projects`
- `skills`

### Example: Editing Your Name

To change the displayed name, edit:

```python
'name': 'Clement',
```

Example:

```python
'name': 'Clement A.',
```

### Example: Editing Your Email

Find:

```python
'email': 'hello@example.com',
```

Replace it with your real email:

```python
'email': 'yourname@email.com',
```

### Example: Editing Achievements

Achievements are stored as a list:

```python
'achievements': [
    {
        'title': 'Academic achievement',
        'year': '2026',
        'description': 'Add a result, award, certification, scholarship, or milestone you are proud of.',
    },
]
```

Each achievement has:

- A title.
- A year.
- A description.

You should replace the placeholder text with your real achievements.

Good achievement examples:

- Completed a certification.
- Won an award.
- Built a project.
- Led a club or team.
- Volunteered for a community cause.
- Achieved strong exam results.
- Completed a work placement.

### Example: Editing Projects

Projects are also stored as a list:

```python
'projects': [
    {
        'title': 'Personal portfolio website',
        'category': 'Django',
        'description': 'A fast, responsive portfolio for sharing achievements, selected work, and contact links.',
        'status': 'Live build',
    },
]
```

Each project has:

- A title.
- A category.
- A description.
- A status.

Good project descriptions should explain:

- What the project does.
- Why you built it.
- What technologies you used.
- What you learned.
- What problem it solves.

## Step 11: Creating the Homepage View

The file:

```text
portfolio/views.py
```

contains the homepage view.

The view imports the portfolio content and sends it to the template:

```python
from django.shortcuts import render

from .content import PORTFOLIO


def home(request):
    return render(request, 'portfolio/home.html', PORTFOLIO)
```

### What This Means

When someone visits the homepage:

1. Django receives the request.
2. Django calls the `home` function.
3. The `home` function loads the `PORTFOLIO` dictionary.
4. Django renders `portfolio/home.html`.
5. The values from `PORTFOLIO` become available inside the template.

## Step 12: Creating Portfolio URLs

The file:

```text
portfolio/urls.py
```

was created.

It contains:

```python
from django.urls import path

from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.home, name='home'),
]
```

This means the portfolio app has a homepage route at:

```text
/
```

The route is named:

```text
portfolio:home
```

Naming routes is useful because tests and templates can refer to the page by name instead of hard-coding the URL.

## Step 13: Connecting App URLs to the Main Project

The main URL file:

```text
config/urls.py
```

was updated to include the portfolio app:

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('portfolio.urls')),
    path('admin/', admin.site.urls),
]
```

This means:

- The homepage is handled by `portfolio.urls`.
- The admin panel is available at `/admin/`.

## Step 14: Creating the Homepage Template

The template file is:

```text
portfolio/templates/portfolio/home.html
```

This file defines the HTML structure of the homepage.

It uses Django template syntax to display values from `portfolio/content.py`.

For example:

```html
<h1>{{ name }}</h1>
```

This displays the value of:

```python
'name': 'Clement'
```

### Template Sections

The homepage template contains:

1. Document setup and metadata.
2. Navigation header.
3. Hero section.
4. Stats/highlights section.
5. About section.
6. Focus areas section.
7. Achievements section.
8. Projects section.
9. Contact section.

### Loading Static Files

At the top of the template:

```django
{% load static %}
```

This enables the `{% static %}` tag.

The CSS file is loaded with:

```html
<link rel="stylesheet" href="{% static 'css/site.css' %}">
```

The hero image is loaded with:

```html
<img src="{% static 'img/portfolio-hero.png' %}" alt="">
```

## Step 15: Designing the Website with CSS

The main stylesheet is:

```text
static/css/site.css
```

The CSS controls:

- Colors.
- Layout.
- Typography.
- Spacing.
- Buttons.
- Navigation.
- Hero image overlay.
- Cards.
- Timeline.
- Responsive behavior.

### Design Direction

The site was redesigned to feel more:

- Professional.
- Enticing.
- Confident.
- Modern.
- Portfolio-ready.

The design uses:

- A strong first viewport.
- A sticky header.
- A dark hero overlay.
- Warm accent colors.
- Professional cards.
- Clear section spacing.
- A structured achievement timeline.
- Responsive mobile layouts.

### Color System

The CSS uses variables such as:

```css
:root {
  --ink: #111c24;
  --muted: #60707a;
  --paper: #f7f4ee;
  --teal: #0f766e;
  --copper: #b56b3c;
  --clay: #e4a55e;
  --graphite: #1f2a30;
}
```

Using variables makes it easier to change the site colors later.

For example, if you want a different accent color, you can update `--teal`, `--copper`, or `--clay`.

### Responsive Design

The CSS includes media queries:

```css
@media (max-width: 900px) {
  ...
}

@media (max-width: 560px) {
  ...
}
```

These rules adjust the layout for tablets and phones.

For example:

- Multi-column sections become single-column.
- The header becomes more compact.
- Project cards stack vertically.
- The timeline becomes easier to read on small screens.

## Step 16: Creating Tests

The file:

```text
portfolio/tests.py
```

contains a simple test:

```python
from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('portfolio:home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Clement')
        self.assertContains(response, 'Achievements')
```

This test checks that:

- The homepage loads successfully.
- The page returns HTTP status code `200`.
- The page contains the name `Clement`.
- The page contains the word `Achievements`.

Tests are important because they confirm the site still works after changes.

## Step 17: Creating .gitignore

The `.gitignore` file was added so temporary or machine-specific files are not committed to version control.

It contains:

```text
.venv/
__pycache__/
*.py[cod]
db.sqlite3
staticfiles/
.env
runserver.err.log
```

### Why These Files Are Ignored

`.venv/` is ignored because it can be recreated from `requirements.txt`.

`__pycache__/` and `*.py[cod]` are ignored because they are generated automatically by Python.

`db.sqlite3` is ignored because it is a local development database.

`staticfiles/` is ignored because it is generated during deployment.

`.env` is ignored because it may contain secrets.

## Step 18: Creating README.md

The `README.md` file was added to explain the basics of running and editing the project.

It includes:

- How to run the site locally.
- Where to edit content.
- Where to replace the hero image.
- Which environment variables to use during deployment.

## Step 19: Running Migrations

Django migrations were applied with:

```powershell
.\.venv\Scripts\python manage.py migrate
```

This created the local SQLite database:

```text
db.sqlite3
```

Even though this portfolio does not currently use custom database models, Django's built-in apps still need database tables for:

- Admin.
- Authentication.
- Sessions.
- Content types.

## Step 20: Running Checks and Tests

The Django system check was run:

```powershell
.\.venv\Scripts\python manage.py check
```

The result was:

```text
System check identified no issues (0 silenced).
```

The tests were run:

```powershell
.\.venv\Scripts\python manage.py test
```

The result was:

```text
Ran 1 test
OK
```

This confirmed the current site is working correctly.

## Step 21: Starting the Development Server

The local server was started with:

```powershell
.\.venv\Scripts\python manage.py runserver 127.0.0.1:8000
```

The site can be opened in a browser at:

```text
http://127.0.0.1:8000/
```

The homepage was checked and returned:

```text
200
```

That means the page is loading successfully.

## Current Project Structure

The important files and folders are:

```text
Clement's Portfolio website/
  .venv/
  config/
    settings.py
    urls.py
    asgi.py
    wsgi.py
  portfolio/
    content.py
    urls.py
    views.py
    tests.py
    templates/
      portfolio/
        home.html
  static/
    css/
      site.css
    img/
      portfolio-hero.png
  docs/
    portfolio_website_build_guide.md
    portfolio_website_build_guide.docx
  scripts/
    create_word_guide.py
  manage.py
  requirements.txt
  README.md
  .gitignore
```

## How to Run the Website Locally

Open PowerShell in the project folder:

```text
C:\Users\damil\OneDrive\Documents\Clement's Portfolio website
```

Then run:

```powershell
.\.venv\Scripts\python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

If the server is already running, refresh the browser after editing files.

## How to Stop the Local Server

In the terminal where the server is running, press:

```text
Ctrl + C
```

This stops the development server.

## How to Edit the Website Content

Most text content is in:

```text
portfolio/content.py
```

This is the file you currently have open in your editor.

You should update:

- Your full name.
- Your actual role or career goal.
- Your real email address.
- Your LinkedIn link.
- Your GitHub link.
- Your achievements.
- Your projects.
- Your skills.
- Your availability text.

After saving the file, refresh the browser.

## Suggested Content to Replace First

Start with these fields:

```python
'email': 'hello@example.com',
'linkedin_url': 'https://www.linkedin.com/',
'github_url': 'https://github.com/',
```

Replace them with your real details.

Then update:

```python
'about': (...)
```

This is one of the most important sections because it tells visitors who you are.

Then update:

```python
'achievements': [...]
```

This is where the portfolio becomes personal and credible.

Then update:

```python
'projects': [...]
```

This is where employers, clients, or collaborators see proof of your ability.

## How to Write Strong Achievements

A weak achievement sounds like this:

```text
I worked hard in school.
```

A stronger achievement sounds like this:

```text
Completed a web development project using Django, HTML, and CSS, building a responsive portfolio that can be deployed to a custom domain.
```

Try to include:

- What you did.
- What tool or skill you used.
- What the outcome was.
- Why it matters.

## How to Write Strong Project Descriptions

A weak project description sounds like this:

```text
Made a website.
```

A stronger project description sounds like this:

```text
Built a responsive personal portfolio using Django templates, static files, and reusable content data to showcase achievements, selected projects, and contact links.
```

Try to include:

- Project name.
- Technologies used.
- Main feature.
- Problem solved.
- What you learned.

## Recommended Next Step 1: Add Your Real Details

Before deployment, replace all placeholder content.

At minimum, update:

- Email address.
- LinkedIn URL.
- GitHub URL.
- About paragraph.
- Achievements.
- Projects.
- Skills.

This is the fastest way to make the portfolio feel like your real website.

## Recommended Next Step 2: Add a Professional Photo

The current hero image is professional and abstract, but a personal portfolio is usually stronger with a real personal signal.

Options:

- Use a professional headshot.
- Add a photo in the About section.
- Replace the abstract hero with a branded image.
- Add project screenshots below the project cards.

If using a headshot, use:

- Good lighting.
- Plain background.
- Clear face.
- Professional clothing.
- High-resolution image.

## Recommended Next Step 3: Add Real Project Pages

Right now, the projects appear as cards on the homepage.

Later, you can create separate pages for each project.

Example URLs:

```text
/projects/portfolio-website/
/projects/django-app/
/projects/coursework-showcase/
```

Each project page could include:

- Problem statement.
- Screenshots.
- Technologies used.
- Your role.
- Challenges.
- What you learned.
- GitHub link.
- Live demo link.

## Recommended Next Step 4: Add a Contact Form

Currently, the contact section uses email and social links.

A future improvement would be a contact form with fields:

- Name.
- Email.
- Message.

This would require:

- A Django form.
- A URL route.
- A view to handle submissions.
- Email settings or database storage.
- Spam protection.

For a first deployed portfolio, a mail link is acceptable. A contact form can come later.

## Recommended Next Step 5: Create a Django Admin Editing System

At the moment, content is edited in `portfolio/content.py`.

That is simple and good for a first version.

Later, you can move achievements and projects into Django models so they can be edited through the admin panel.

For example, you could create:

```python
class Achievement(models.Model):
    title = models.CharField(max_length=200)
    year = models.CharField(max_length=20)
    description = models.TextField()
```

Then you could manage achievements at:

```text
/admin/
```

This is more powerful, but it is also more complex.

## Recommended Next Step 6: Put the Project in Git

The folder currently has project files that should be tracked with Git.

Git is useful because it:

- Saves the history of your changes.
- Helps you recover from mistakes.
- Makes deployment easier.
- Lets you publish the code to GitHub.

To initialize Git:

```powershell
git init
git add .
git commit -m "Initial Django portfolio website"
```

Then create a GitHub repository and push the code.

## Recommended Next Step 7: Prepare for Deployment

Before deploying, change production settings.

The project already supports these environment variables:

```text
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=your-long-random-secret-key
DJANGO_ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### What DJANGO_DEBUG Does

`DJANGO_DEBUG` controls Django debug mode.

During local development:

```text
DJANGO_DEBUG=True
```

In production:

```text
DJANGO_DEBUG=False
```

Never run a public Django site with debug mode on.

### What DJANGO_SECRET_KEY Does

`DJANGO_SECRET_KEY` is used by Django for security features.

In production, use a strong random secret key.

Do not share it publicly.

Do not commit it to GitHub.

### What DJANGO_ALLOWED_HOSTS Does

`DJANGO_ALLOWED_HOSTS` tells Django which domains are allowed to serve the site.

Example:

```text
DJANGO_ALLOWED_HOSTS=clementportfolio.com,www.clementportfolio.com
```

Replace those with your actual domain.

## Recommended Next Step 8: Choose a Hosting Provider

Because this is a Django website, you need hosting that supports Python web applications.

Good options include:

- Render.
- Railway.
- Fly.io.
- PythonAnywhere.
- DigitalOcean App Platform.
- A VPS such as DigitalOcean, Linode, or Hetzner.

For a beginner-friendly Django deployment, PythonAnywhere or Render is often easier than managing a VPS.

## Recommended Next Step 9: Connect Your Domain

You said you already have a domain name.

After choosing a hosting provider, the provider will give you DNS instructions.

Typical DNS records include:

```text
A record
CNAME record
```

Common setup:

- `yourdomain.com` points to the hosting provider.
- `www.yourdomain.com` points to the hosting provider.

The exact DNS values depend on your hosting provider.

Once DNS is updated, it can take minutes or hours to fully work.

## Recommended Next Step 10: Add HTTPS

Your live website should use HTTPS.

Most modern hosting providers include free HTTPS through Let's Encrypt.

Your final website should open as:

```text
https://yourdomain.com
```

not just:

```text
http://yourdomain.com
```

HTTPS is important because:

- It protects visitors.
- It looks professional.
- Browsers trust it more.
- Search engines prefer it.

## Recommended Next Step 11: Add SEO Basics

The template already has a description meta tag:

```html
<meta name="description" content="{{ name }} portfolio: achievements, selected work, and contact information.">
```

Later, you can improve SEO by adding:

- A stronger page title.
- A better meta description.
- Open Graph tags for social sharing.
- A favicon.
- A sitemap.
- A robots.txt file.

## Recommended Next Step 12: Add Analytics

After deployment, you may want to know how many people visit the site.

Options include:

- Google Analytics.
- Plausible.
- Umami.

Privacy-friendly analytics tools are often better for personal portfolios.

## Recommended Next Step 13: Add a Custom Favicon

A favicon is the small icon shown in the browser tab.

You can create:

```text
static/img/favicon.ico
```

Then add it in the template:

```html
<link rel="icon" href="{% static 'img/favicon.ico' %}">
```

This makes the site feel more complete and professional.

## Recommended Next Step 14: Add Project Screenshots

The current project cards are text-based.

For a stronger portfolio, add screenshots of your work.

You could create:

```text
static/img/projects/
```

Then add images like:

```text
static/img/projects/portfolio-site.png
static/img/projects/weather-app.png
static/img/projects/task-manager.png
```

Project screenshots help visitors trust your work faster.

## Recommended Next Step 15: Improve Accessibility

The site already uses semantic sections and readable text structure.

Future accessibility improvements:

- Add descriptive alt text for meaningful images.
- Check color contrast.
- Test keyboard navigation.
- Make sure focus states are visible.
- Avoid using images that contain important unreadable text.

Accessibility is important because it makes the site usable for more people and shows professional care.

## Recommended Next Step 16: Make It More Personal

The design is professional, but the biggest improvement will come from real content.

Add details that make the site clearly yours:

- Your real career goal.
- Your strongest achievements.
- Your best projects.
- Your story.
- Your values.
- Your technical interests.
- Your learning journey.

Visitors should understand within 10 seconds:

- Who you are.
- What you do.
- What you are proud of.
- How to contact you.

## Maintenance Checklist

Use this checklist whenever you update the website:

- Update `portfolio/content.py`.
- Save the file.
- Refresh the local browser.
- Run `python manage.py check`.
- Run `python manage.py test`.
- Check the page on mobile size.
- Commit changes to Git.
- Deploy changes.
- Confirm the live site still works.

## Common Problems and Fixes

### Problem: The Website Does Not Load

Try:

```powershell
.\.venv\Scripts\python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

### Problem: CSS Changes Do Not Appear

Try:

- Refresh the browser.
- Hard refresh with `Ctrl + F5`.
- Confirm the file being edited is `static/css/site.css`.
- Confirm the template links to `{% static 'css/site.css' %}`.

### Problem: Content Changes Do Not Appear

Try:

- Save `portfolio/content.py`.
- Refresh the browser.
- Restart the Django server if needed.
- Check for Python syntax errors, especially missing commas or quotes.

### Problem: Django Shows a Syntax Error

This usually means something in `content.py` was edited incorrectly.

Check for:

- Missing commas.
- Missing quotation marks.
- Unclosed brackets.
- Incorrect indentation.

### Problem: Domain Does Not Work After Deployment

Check:

- DNS records are correct.
- `DJANGO_ALLOWED_HOSTS` includes your domain.
- HTTPS is configured.
- The hosting provider has finished provisioning.
- DNS propagation has completed.

## Best Way to Continue From Here

The best next sequence is:

1. Replace placeholder content in `portfolio/content.py`.
2. Add your real email, LinkedIn, and GitHub.
3. Add three real achievements.
4. Add three real projects.
5. Replace or personalize the hero image.
6. Initialize Git.
7. Push the project to GitHub.
8. Choose a hosting provider.
9. Configure environment variables.
10. Deploy the Django app.
11. Point your domain to the deployed app.
12. Enable HTTPS.
13. Test the live website on phone and desktop.

## Summary

This portfolio was built as a clean Django application with a professional homepage and a simple editing structure.

The most important files are:

- `portfolio/content.py` for your content.
- `portfolio/templates/portfolio/home.html` for the page structure.
- `static/css/site.css` for the design.
- `config/settings.py` for Django configuration.
- `config/urls.py` and `portfolio/urls.py` for routing.

The site is ready for personalization. The next major step is replacing placeholder content with real achievements, real project details, and real contact links. After that, the site can be deployed and connected to your domain.
