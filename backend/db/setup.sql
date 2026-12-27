-- Creates the app's login and databases. Run once as the postgres superuser:
--   psql -h localhost -p 5433 -d postgres -v pw="<password from .env>" -f db/setup.sql
\set ON_ERROR_STOP on
SELECT format('CREATE ROLE airoadmap LOGIN PASSWORD %L', :'pw')
 WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'airoadmap') \gexec
SELECT format('ALTER ROLE airoadmap PASSWORD %L', :'pw') \gexec
SELECT 'CREATE DATABASE airoadmap OWNER airoadmap'
 WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'airoadmap') \gexec
SELECT 'CREATE DATABASE airoadmap_test OWNER airoadmap'
 WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'airoadmap_test') \gexec
\echo 'Done: login airoadmap, databases airoadmap and airoadmap_test.'
