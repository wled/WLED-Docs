# Local preview image: mkdocs-material plus the plugins used in mkdocs.yml
FROM squidfunk/mkdocs-material
RUN pip install --no-cache-dir mkdocs-redirects
