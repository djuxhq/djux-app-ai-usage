# Djux App: Ai Usage

Token usage, cost tracking, and rate-limit metadata.

## Install

Add `ai_usage` to `INSTALLED_APPS`, include `ai_usage.urls`,
and run migrations.

```python
INSTALLED_APPS += ["ai_usage"]
urlpatterns += [path("api/ai-usage/", include("ai_usage.urls"))]
```

## API

- `GET /api/ai-usage/usage/` - list records
- `POST /api/ai-usage/usage/` - create a record
- `GET /api/ai-usage/usage/<slug>/` - retrieve a record
- `PUT/PATCH /api/ai-usage/usage/<slug>/` - update a record
- `DELETE /api/ai-usage/usage/<slug>/` - delete a record

The primary model is `AiUsageRecord`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
