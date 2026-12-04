# Mazenod Community Economic Hub (MCEH)

**Tagline:** Connecting People, Creating Opportunities, Growing Communities.

A Django-based community economic platform for Mazenod and surrounding communities in Lesotho. This package provides a runnable foundation with registration, multiple role assignments, public module listings, listing moderation, enquiries, job applications, food-price submissions, a basic KasiBiz sales/expense tracker, a REST API foundation, WhatsApp integration hooks and a Scrapy project skeleton.

## Phase 1 decisions
- Independent community development initiative
- Free essential access for community members
- Online cloud hosting
- English and Sesotho language settings
- No online payments in Phase 1
- Default currency: LSL

## Included modules
1. JobConnect – employment listings and applications
2. AgriConnect – produce listings and buyer enquiries
3. BizConnect – business listings
4. FoodPrice – verified food price observations
5. SkillUp – training listings
6. MoveSmart – transport listings
7. KasiBiz – basic sales and expense recording
8. EcoCash – recycling listings
9. HandyConnect – home service listings
10. Economic Intelligence – opportunity listings

The ten modules share a configurable listing engine. Module-specific advanced workflows (for example, full inventory management, course certificates, route scheduling, collection dispatch and supplier procurement) are extension points and require further implementation and testing before production use.

## Requirements
- Python 3.11+
- SQLite for local evaluation; PostgreSQL recommended for production
- Internet connection for Bootstrap and Font Awesome CDN assets

## Local installation (Windows PowerShell)
```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations hub
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Local installation (Linux/macOS)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations hub
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## First administrator
Create a superuser with `createsuperuser`. Django superusers have staff access to `/dashboard/admin/` and `/django-admin/`. Regular users can register at `/register/`. Registration assigns the selected role; users may request additional roles through an administrator-managed process.

## Important routes
- `/` – public homepage
- `/register/` – registration
- `/login/` – login
- `/dashboard/` – user dashboard
- `/dashboard/listings/new/` – submit a listing
- `/dashboard/admin/` – listing moderation (staff only)
- `/food-prices/` – verified food price observations
- `/dashboard/kasi-biz/` – basic sales and expense tracker
- `/api/v1/listings/` – public published listings API
- `/api/v1/prices/` – verified price observations API
- `/django-admin/` – Django administration

## Listing moderation
New member listings are set to `pending`. Staff users can approve or reject them in the administration dashboard. Only published listings appear in public module pages and public API results.

## WhatsApp setup
Set these variables in `.env`:
- `WHATSAPP_TOKEN`
- `WHATSAPP_PHONE_NUMBER_ID`
- `WHATSAPP_VERIFY_TOKEN`
- `WHATSAPP_APP_SECRET`
- `WHATSAPP_API_VERSION`

The helper is in `hub/whatsapp.py`; webhook routes are in `hub/whatsapp_urls.py`. Configure the public webhook URL in Meta Developer settings. Implement persistent webhook event processing, opt-in checks, approved templates and delivery status handling before enabling live messaging. Never commit tokens to source control.

## Scrapy
The Scrapy project is under `scrapy_project/`. It contains an example spider and validation pipeline. Replace `example.org` with a source only after confirming that collection is permitted. Imported content must be reviewed before publication. Run from `scrapy_project/`:
```bash
scrapy list
scrapy crawl example_public_source
```

## Production deployment checklist
1. Use a cloud VPS with a supported Ubuntu LTS release.
2. Configure PostgreSQL and a dedicated database user.
3. Set `DEBUG=False`, a strong `SECRET_KEY`, `ALLOWED_HOSTS` and `DATABASE_URL`.
4. Configure Gunicorn behind Nginx.
5. Configure HTTPS and secure cookies.
6. Run migrations and `collectstatic`.
7. Store media in durable object storage; protect private CVs and documents.
8. Configure Redis/Celery for asynchronous notifications and scraping.
9. Configure encrypted off-server backups and test restoration.
10. Configure monitoring, logs, rate limits and security updates.
11. Review applicable Lesotho privacy and data protection requirements.
12. Run the test suite and conduct a security review before public launch.

## Known Phase 1 limitations
- No payment processing is included.
- The WhatsApp helper is a sending integration foundation, not a complete production messaging service.
- The webhook validates signatures when an app secret is configured but does not yet persist/process all event types.
- Sesotho language configuration is present; complete human-reviewed translations still need to be supplied.
- Generic listings support the ten module categories; advanced module-specific workflows are not all implemented.
- Email verification, password reset email delivery, CV privacy controls, object-level permission policies, full audit coverage and comprehensive automated tests must be completed before a public production launch.

## Security
Never expose `.env`, access tokens, database passwords, CV files or private user information. Use HTTPS, least-privilege roles, secure file handling, backups and tested authorization policies.
