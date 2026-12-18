# Local preview image: mkdocs-material plus the plugins used in mkdocs.yml
FROM squidfunk/mkdocs-material:9.8.2
RUN pip install --no-cache-dir mkdocs-redirects==1.2.3
