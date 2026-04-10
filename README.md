# Build an ELT Pipeline 
Source: [jayzern](https://www.youtube.com/watch?v=OLXkGB7krGo)
1. Set up

```bash
uv init -python 3.10
uv venv -python 3.10
uv run dbt init # name and type of database
cd  data_pipeline # name of the db

```

2. Configure dbt_project.yml
See dbt version [Github dbt labs](https://github.com/dbt-labs/dbt-utils/releases)

- seed/ : For data is not going to change very often
- snapshots/ : For incremental model
- test/ : Has 2 types (singular and genetic)

3. Create source and staging tables
Set up stg_tpch_orders.sql and stg_tpch_orders.yml
```bash
dbt run
dbt run -s stg_tpch_orders # run for a specific file
```
4. Transformed models (fact tables, data marts)
- fact table: produced by an operational measurement event in the real world. Always contain foreign keys for each of its associated dimensions.
  
5. Create Macros
macro function is a way to reuse business logic across multiple model
6. Genetic and Singular Tests
7. Deploy models using Airflow
Down load astronomy: https://www.astronomer.io/docs/astro/cli/install-cli
```bash
uv add astro
mkdir dbt-dag
cd dbt-dag
astro dev init
```
Make modifications in dockerfile and requirements
```bash
astro dev start
```
Access: localhost:8080
