# Local preview image; docs/, src/ and public/ are mounted at runtime
FROM node:24-slim
WORKDIR /site
COPY package.json package-lock.json ./
RUN npm ci
COPY astro.config.mjs tsconfig.json ./
EXPOSE 4321
CMD ["npm", "run", "dev", "--", "--host"]
