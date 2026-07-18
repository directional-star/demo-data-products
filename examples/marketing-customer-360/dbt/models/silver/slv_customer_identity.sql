-- medallion: silver
-- Template-only dbt model. Deduplicates CRM contacts to one customer row.

with ranked as (
    select
        contact_id,
        email_hash,
        marketing_opt_in,
        country_code,
        source_updated_at,
        row_number() over (
            partition by contact_id
            order by source_updated_at desc, ingested_at desc
        ) as row_rank
    from {{ ref('brz_crm_contacts') }}
)

select
    contact_id as customer_id,
    email_hash,
    marketing_opt_in,
    country_code,
    source_updated_at as customer_updated_at
from ranked
where row_rank = 1
