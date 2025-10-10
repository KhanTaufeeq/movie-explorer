FROM node:22.17.0

WORKDIR /app

COPY package.json package-lock.json ./

COPY . .

RUN npm install

CMD ["npm", "run", "dev"]
