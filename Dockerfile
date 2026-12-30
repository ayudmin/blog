FROM nginx:alpine
RUN mkdir /blog
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html /blog
COPY styles.css /blog
