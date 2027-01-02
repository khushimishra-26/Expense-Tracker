# Stage 1: Build React application
FROM node:26-alpine AS build

WORKDIR /app

# Copy dependency files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy source code
COPY . .

# API URL used by React
ARG VITE_API_URL=/api
ENV VITE_API_URL=$VITE_API_URL

# Build production frontend
RUN npm run build


# Stage 2: Serve using Nginx
FROM nginx:alpine

# Copy Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy production build
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]