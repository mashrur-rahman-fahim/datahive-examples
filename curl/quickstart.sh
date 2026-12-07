#!/usr/bin/env sh
# DataHive quickstart with cURL. Set DATAHIVE_API_KEY first.
# 1. Create a job (201). wait=true returns the items inline for small jobs.
curl -X POST "https://datahive-api.mashrurrahman.com/api/v1/jobs?wait=true" \
  -H "Authorization: Bearer $DATAHIVE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: 7f6c1a2e-order-42" \
  -d '{"kind": "page_info", "params": {"url": "https://www.facebook.com/DailyProthomAlo"}}'

# 2. Larger jobs: create, then poll and page through the items
curl -X POST "https://datahive-api.mashrurrahman.com/api/v1/jobs" \
  -H "Authorization: Bearer $DATAHIVE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "profile_posts", "params": {"url": "https://www.facebook.com/DailyProthomAlo"}, "max_items": 50}'

# Replace JOB_ID with the "id" from the create response
curl "https://datahive-api.mashrurrahman.com/api/v1/jobs/JOB_ID" -H "Authorization: Bearer $DATAHIVE_API_KEY"
curl "https://datahive-api.mashrurrahman.com/api/v1/jobs/JOB_ID/items?limit=100" -H "Authorization: Bearer $DATAHIVE_API_KEY"
