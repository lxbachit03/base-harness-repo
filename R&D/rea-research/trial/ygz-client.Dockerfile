FROM node:24.24.0-bookworm-slim
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1
COPY app/package.json app/package-lock.json ./
RUN npm ci --legacy-peer-deps --ignore-scripts --no-audit --no-fund
COPY app/ ./
ENV API_ENDPOINT=http://api.example.test/ APP_URL=http://localhost:3000 NEXT_PUBLIC_CLOUDINARY_CLOUD_NAME=demo NEXT_PUBLIC_CRYPTO_SECRET=trial-only
RUN npm run build
