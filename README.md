# rental-management-django


1. Create project & app: django-admin startproject rental_project; python manage.py startapp rental_app
2. Add settings, install requirements
3. Apply migrations: python manage.py makemigrations && python manage.py migrate
4. Run server: python manage.py runserver


API endpoints:
- GET/POST /api/rules/
- GET/POST /api/fees/
- GET/POST /api/units/
- POST /api/units/{id}/validate_pricing/ -> runs validation and returns computed values or error


Example curl (validate a unit):


curl -X POST http://127.0.0.1:8000/api/units/1/validate_pricing/ -H "Content-Type: application/json"


Logging: checks file rental_app.log (configured in settings.py). All API operations log key events and validation errors.


---
# Notes on optimization & design choices


- Business logic isolated in services.py so it's testable and reusable (single responsibility).
- Decimal used for accurate financial arithmetic.
- Model-level validation (Rule.clean) to prevent saving inconsistent rules.
- DB transactions in services.validate_unit_pricing to ensure read-consistency if later extended to update operations.
- Logging used at INFO/WARNING/ERROR levels; errors include context to speed debugging.
- APIs built with DRF ModelViewSets for quick CRUD + custom action for validation.
- Unit tests cover happy path and a failing path; add more tests for edge cases as needed.
