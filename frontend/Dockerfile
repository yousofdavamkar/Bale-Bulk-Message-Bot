FROM node:22-alpine

WORKDIR /app

COPY package.json package.json
COPY tsconfig.json tsconfig.json
COPY next-env.d.ts next-env.d.ts
COPY next.config.ts next.config.ts
COPY src ./src
COPY public ./public

RUN npm install
RUN npm run build

EXPOSE 3000

CMD ["npm", "run", "start"]
