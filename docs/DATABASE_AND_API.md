# Database and API notes

The initial runnable schema is in `hub/models.py`. It includes users, roles, community areas, profiles, generic economic listings, job applications, enquiries, notifications, food price observations, basic sales, expenses and audit events.

The full module-specific schema in the project specification should be implemented incrementally as dedicated Django models and migrations. Avoid putting unrelated structured data into a single generic text field when a module-specific model is required.

## API
- GET `/api/v1/listings/`
- GET `/api/v1/listings/{uuid}/`
- GET `/api/v1/prices/`
- GET `/api/v1/notifications/` (authenticated)

The API uses DRF pagination and filtering. Add write serializers and explicit owner-scoped querysets only after the relevant permission tests are in place.
