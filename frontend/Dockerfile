# Development image: runs the Vite dev server. Phase 6 can add a production build served by nginx.
FROM node:22-alpine

WORKDIR /app

# Install exact versions from package-lock.json; cached until the lockfile changes.
COPY package.json package-lock.json .npmrc ./
RUN npm ci

COPY . .

EXPOSE 5173
CMD ["npm", "run", "dev"]
