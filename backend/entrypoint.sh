#!/bin/sh
set -e

cd /app

# Run optional startup tasks before launching the main container command.
if [ "${RUN_MIGRATIONS:-false}" = "true" ]; then
	uv run python manage.py migrate --noinput
fi

if [ "${RUN_COLLECTSTATIC:-false}" = "true" ]; then
	uv run python manage.py collectstatic --noinput
fi

exec "$@"
