# 使用带 Apache 的 PHP 官方镜像
FROM php:8.2-apache

# 复制网页文件
COPY ./public/ /var/www/html/

# 复制自定义虚拟主机配置
COPY default.conf /etc/apache2/sites-available/000-default.conf

COPY default.conf /var/www/html/config/index.html

RUN chown -R www-data /var/www/html

# 启用必要模块（可选）
RUN a2enmod rewrite

# 暴露 80 端口
EXPOSE 80

# 启动 Apache 在前台运行
CMD ["apache2-foreground"]
