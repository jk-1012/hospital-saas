#!/bin/sh

# wait-for-db.sh

set -e

# Check if the database is ready
until nc -z "$DB_HOST" "$DB_PORT"; do
  >&2 echo "Postgres is unavailable - sleeping"
  sleep 1
done

>&2 echo "Postgres is up - executing command"