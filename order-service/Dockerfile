
FROM php:8.2-cli

WORKDIR /app

RUN docker-php-ext-install pdo_mysql

COPY index.php .

EXPOSE 5002

CMD ["php", "-S", "0.0.0.0:5002", "index.php"]
