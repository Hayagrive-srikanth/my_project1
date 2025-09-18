# Use the official Postgres image as the base
FROM postgres:15

# Copy any initialization scripts into the container (optional)
COPY init.sql /docker-entrypoint-initdb.d/

# Expose the default Postgres port
EXPOSE 5432
