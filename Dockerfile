FROM node:20-slim AS web
WORKDIR /web
COPY BankingSystem/package.json BankingSystem/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY BankingSystem/public ./public
COPY BankingSystem/src ./src
RUN GENERATE_SOURCEMAP=false npm run build

FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements-web.txt ./
RUN pip install --no-cache-dir -r requirements-web.txt
COPY backend/app ./app
COPY --from=web /web/build ./static
ENV PYTHONUNBUFFERED=1
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
