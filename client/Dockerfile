# Use nginx for serving static client files
FROM nginx:alpine

# Copy static files (overridden by volume in development)
COPY . /usr/share/nginx/html

# Expose port
EXPOSE 80