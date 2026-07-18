-- medallion: bronze
-- Template-only dbt model. Replace source placeholders before use.

select
    cast(contact_id as varchar) as contact_id,
    cast(email_hash as varchar) as email_hash,
    cast(marketing_opt_in as boolean) as marketing_opt_in,
    cast(country_code as varchar) as country_code,
    cast(updated_at as timestamp_ntz) as source_updated_at,
    cast(_ingested_at as timestamp_ntz) as ingested_at
from {{ source('raw_marketing', 'crm_contacts') }}
