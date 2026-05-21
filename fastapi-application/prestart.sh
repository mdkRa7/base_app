#!/usr/bin/env bash

set -e

echo "Run migrations..."
alembic upgrade head
echo "All migrations were applied by alembic"

exec "$@"

