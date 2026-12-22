FROM node:18-alpine AS build

WORKDIR /app
COPY package*.json ./
RUN npm ci

COPY . .
ARG GLYPH_PUBLIC_BASE=/
RUN npm run check && GLYPH_PUBLIC_BASE="$GLYPH_PUBLIC_BASE" npm run build

FROM nginx:1.25-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
