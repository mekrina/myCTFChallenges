FROM php:7.3-cli

# 安装 redis-server
RUN curl -O http://download.redis.io/releases/redis-5.0.7.tar.gz \
    && tar xf redis-5.0.7.tar.gz
RUN cd redis-5.0.7 \
    && sed -i "s/const char \*SDS_NOINIT;/extern &/" src/sds.h \
    # make error otherwise
    && make
RUN apt-get update \
    && apt-get install -y netcat

COPY redis.conf /redis-5.0.7/

RUN mkdir /app

WORKDIR /app

COPY index.php start.sh readflag.c /app/

RUN gcc -o /readflag readflag.c

RUN chmod +x /app/start.sh

RUN adduser --no-create-home app

RUN chown -R app /app

RUN chown -R app /redis-5.0.7

EXPOSE 80

ENTRYPOINT ["/app/start.sh"]
