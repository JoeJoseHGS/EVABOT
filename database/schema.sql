CREATE TABLE countries(
        id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        country_code VARCHAR(3) NOT NULL UNIQUE,
        country_name VARCHAR(100) NOT NULL,
        is_active BOOLEAN NOT NULL DEFAULT TRUE,
        created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE locations (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country_id BIGINT NOT NULL,
    location_code VARCHAR(20) NOT NULL UNIQUE,
    location_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_location_country
        FOREIGN KEY (country_id)
        REFERENCES countries(id),
    CONSTRAINT uq_location_country_id
        UNIQUE (country_id, id)
);


CREATE TABLE grades (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country_id BIGINT NOT NULL,
    grade_code VARCHAR(20) NOT NULL,
    grade_name VARCHAR(100) NOT NULL,
    description TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_grade_country
        FOREIGN KEY (country_id)
        REFERENCES countries(id),
    CONSTRAINT uq_grade_country_code
        UNIQUE (country_id, grade_code),
    CONSTRAINT uq_grade_country_id
        UNIQUE (country_id, id)
);

CREATE TABLE employees (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_number VARCHAR(30) NOT NULL UNIQUE,
    country_id BIGINT NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    date_of_joining DATE NOT NULL,
    grade_id BIGINT NOT NULL,
    location_id BIGINT NOT NULL,
    manager_id BIGINT,
    employment_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_employees_country_id
        UNIQUE (country_id, id),
    CONSTRAINT fk_employee_country
        FOREIGN KEY (country_id)
        REFERENCES countries(id),
    CONSTRAINT fk_employee_grade_country
        FOREIGN KEY (country_id, grade_id)
        REFERENCES grades(country_id, id),
    CONSTRAINT fk_employee_location_country
        FOREIGN KEY (country_id, location_id)
        REFERENCES locations(country_id, id),
    CONSTRAINT fk_employee_manager_country
        FOREIGN KEY (country_id, manager_id)
        REFERENCES employees(country_id, id),
    CONSTRAINT chk_employee_not_own_manager
        CHECK (manager_id IS NULL OR manager_id <> id),
    CONSTRAINT chk_employment_status
        CHECK (employment_status IN ('ACTIVE', 'INACTIVE', 'ON_LEAVE'))
);

CREATE TABLE policies (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country_id BIGINT NOT NULL,
    location_id BIGINT,
    policy_code VARCHAR(50) NOT NULL,
    policy_name VARCHAR(150) NOT NULL,
    version INTEGER NOT NULL,
    description TEXT,
    effective_from DATE NOT NULL,
    effective_to DATE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_policy_country
        FOREIGN KEY (country_id)
        REFERENCES countries(id),
    CONSTRAINT fk_policy_location_country
        FOREIGN KEY (country_id, location_id)
        REFERENCES locations(country_id, id),
    CONSTRAINT chk_policy_version
        CHECK (version > 0),
    CONSTRAINT chk_policy_effective_dates
        CHECK (
            effective_to IS NULL
            OR effective_to >= effective_from
        )
);

CREATE TABLE holidays (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country_id BIGINT NOT NULL,
    location_id BIGINT,
    holiday_name VARCHAR(150) NOT NULL,
    holiday_date DATE NOT NULL,
    description TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_holiday_country
        FOREIGN KEY (country_id)
        REFERENCES countries(id),
    CONSTRAINT fk_holiday_location_country
        FOREIGN KEY (country_id, location_id)
        REFERENCES locations(country_id, id)
);

CREATE TABLE idempotency_keys (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    idempotency_key VARCHAR(255) NOT NULL UNIQUE,
    request_hash VARCHAR(64) NOT NULL,
    response_status INTEGER,
    response_body JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at TIMESTAMPTZ NOT NULL,
    CONSTRAINT chk_idempotency_expiry
        CHECK (expires_at > created_at),
    CONSTRAINT chk_response_status
        CHECK (
            response_status IS NULL
            OR response_status BETWEEN 100 AND 599
        )
);



