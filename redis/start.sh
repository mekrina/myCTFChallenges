#!/bin/bash

echo $GZCTF_FLAG > /flag \
    && chmod 400 /flag \
    && unset GZCTF_FLAG \
    && chmod 4111 /readflag

su app -c "/redis-5.0.7/src/redis-server /redis-5.0.7/redis.conf &"

su app -c "php -S 0.0.0.0:80 -t /app"