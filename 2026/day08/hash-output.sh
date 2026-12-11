#!/bin/sh

while read line; do
    echo -n "$line" | sha256sum | awk '{ print $1 }'
done
