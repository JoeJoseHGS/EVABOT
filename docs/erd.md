
# EVABOT HR Database – Entity Relationship Design

## 1. Overview

EVABOT uses PostgreSQL as its relational database.

The database supports:
- Multiple countries.
- Country-specific employee grades.
- Employee reporting hierarchies.
- Country and location-specific HR policies.
- Country and location-specific holidays.
- Idempotency for future write operations.

## 2. Database Tables

1. countries
2. locations
3. grades
4. employees
5. policies
6. holidays
7. idempotency_keys

## 3. Table Relationships

- One country can have multiple locations.
- One country can have multiple grades.
- One country can have multiple employees.
- One location can have multiple employees.
- One grade can be assigned to multiple employees.
- One country can have multiple policies.
- One location can have multiple location-specific policies.
- One country can have multiple holidays.
- One location can have multiple location-specific holidays.
- One employee can manage multiple employees.
- An employee can have zero or one manager.

## 4. Business Rules

### Countries and Locations
- Country codes must be unique.
- Every location must belong to a country.

### Grades
- Grade codes must be unique within a country.
- Employees must be assigned a grade belonging to their country.

### Employees
- Employee numbers must be unique.
- Email addresses must be unique.
- Every employee must have a valid country and location.
- Managers must belong to the same country.
- Employees cannot report to themselves.
- Reporting cycles are prohibited.

### Policies
- Policies can be country-wide or location-specific.
- Policy versions must be unique within their country and location scope.
- Effective end date cannot precede effective start date.
- Previous policy versions must be retained.

### Holidays
- Holidays can be country-wide or location-specific.
- A location-specific holiday must belong to the specified country.

### Idempotency
- Every idempotency key must be unique.
- The request hash must be stored.
- Repeated requests must not create duplicate operations.
- Expired keys can be cleaned up according to the retention policy.

## 5. Synthetic Countries

| Country | Code | Location |
|---|---|---|
| India | IND | Chennai |
| United States | USA | New York |
| United Kingdom | GBR | London |
| Canada | CAN | Toronto |

## 6. Database Constraints

- Primary key constraints.
- Foreign key constraints.
- Unique constraints.
- NOT NULL constraints.
- CHECK constraints.
- Composite foreign keys for country consistency.
- Effective date validation.
- Reporting hierarchy validation.

## 7. ERD Diagram

See the Mermaid ERD diagram in this document.

## 8. Technology

- Database: PostgreSQL
- Backend: Python FastAPI
- ORM: SQLAlchemy
- Schema validation: Pydantic
