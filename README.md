# Grupo Lacaliar

Corporate website for Grupo Lacaliar, a Mexico-based real estate investment and asset management company.

Pages are rendered by Django. Visual styling uses Tailwind CSS. Motion handles entrance and scroll animation. Interface pieces follow the shadcn/ui component patterns (button, field, card, badge, sheet) as server-rendered markup, so each page keeps its own HTML for search engines.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm install
npm run build
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

While editing styles or motion, run `npm run dev` in a second terminal so the CSS and script rebuild on save.

## Edit content

All public copy, leadership profiles, contact details, and financial figures live in `website/content.py`.

- Leave a financial `value` as `None` to show **To Be Announced**.
- Set `currency` to `USD` or `MXN` on monetary indicators. Do not copy one figure into another: net worth, gross asset value, portfolio value, and transaction volume are separate.
- Leave a leader’s `name` as `None` until that person is confirmed. The site prints **To Be Announced** and does not invent a biography.
- Set `statement_approved` to `True` only after the wording is approved. Until then the profile is labeled pending.
- Set `email` and `phone` when those channels are confirmed. The street address is marked as a sample until `address_is_placeholder` is set to `False`.

Contact form messages are stored in the database. Create an admin user with `python manage.py createsuperuser` and open `/admin/` to read them.

## Checks

```powershell
python manage.py test
```
