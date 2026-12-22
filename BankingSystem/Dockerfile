FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

# docker-compose runs the backend separately on port 8000.
ENV REACT_APP_BACKEND_URL=http://localhost:8000
RUN npm run build
RUN npm install -g serve

EXPOSE 3000

CMD ["serve", "-s", "build", "-l", "3000"]
