-- Template only. Review before use in a dbt project.
with source as (
    select
        <id_column> as <entity_id>,
        cast(<updated_column> as timestamp_ntz) as updated_at
    from {{ ref('<upstream_model>') }}
)

select
    <entity_id>,
    updated_at
from source
