INSERT INTO countries (country_code, country_name)
VALUES
    ('IND', 'India'),
    ('USA', 'United States'),
    ('GBR', 'United Kingdom'),
    ('CAN', 'Canada');

INSERT INTO locations (
    country_id,
    location_code,
    location_name,
    city
)
SELECT
    c.id,
    v.location_code,
    v.location_name,
    v.city
FROM (
    VALUES
        ('IND', 'IND-CHN', 'Chennai Office', 'Chennai'),
        ('USA', 'USA-NYC', 'New York Office', 'New York'),
        ('GBR', 'GBR-LON', 'London Office', 'London'),
        ('CAN', 'CAN-TOR', 'Toronto Office', 'Toronto')
) AS v(country_code, location_code, location_name, city)
JOIN countries c ON c.country_code = v.country_code;

INSERT INTO grades (
    country_id,
    grade_code,
    grade_name,
    description
)
SELECT
    c.id,
    v.grade_code,
    v.grade_name,
    v.description
FROM (
    VALUES
        ('IND', 'IN-G1', 'Associate', 'India Associate'),
        ('IND', 'IN-G2', 'Senior Associate', 'India Senior Associate'),
        ('IND', 'IN-G3', 'Team Lead', 'India Team Lead'),

        ('USA', 'US-G1', 'Analyst', 'USA Analyst'),
        ('USA', 'US-G2', 'Senior Analyst', 'USA Senior Analyst'),
        ('USA', 'US-G3', 'Manager', 'USA Manager'),

        ('GBR', 'UK-G1', 'Associate', 'UK Associate'),
        ('GBR', 'UK-G2', 'Senior Associate', 'UK Senior Associate'),

        ('CAN', 'CA-G1', 'Associate', 'Canada Associate'),
        ('CAN', 'CA-G2', 'Team Lead', 'Canada Team Lead')
) AS v(country_code, grade_code, grade_name, description)
JOIN countries c ON c.country_code = v.country_code;

INSERT INTO employees (
    employee_number,
    country_id,
    full_name,
    email,
    date_of_joining,
    grade_id,
    location_id
)
SELECT
    v.employee_number,
    c.id,
    v.full_name,
    v.email,
    v.date_of_joining::DATE,
    g.id,
    l.id
FROM (
    VALUES
        ('EMP001', 'IND', 'Arun Kumar', 'arun@example.com', '2024-01-10', 'IN-G3', 'IND-CHN'),
        ('EMP002', 'USA', 'John Smith', 'john@example.com', '2023-05-15', 'US-G3', 'USA-NYC'),
        ('EMP003', 'GBR', 'David Wilson', 'david@example.com', '2024-03-01', 'UK-G2', 'GBR-LON'),
        ('EMP004', 'CAN', 'Sarah Brown', 'sarah@example.com', '2023-08-20', 'CA-G2', 'CAN-TOR')
) AS v(employee_number, country_code, full_name, email, date_of_joining, grade_code, location_code)
JOIN countries c ON c.country_code = v.country_code
JOIN grades g ON g.country_id = c.id AND g.grade_code = v.grade_code
JOIN locations l ON l.country_id = c.id AND l.location_code = v.location_code;

INSERT INTO employees (
    employee_number,
    country_id,
    full_name,
    email,
    date_of_joining,
    grade_id,
    location_id,
    manager_id
)
SELECT
    v.employee_number,
    c.id,
    v.full_name,
    v.email,
    v.date_of_joining::DATE,
    g.id,
    l.id,
    m.id
FROM (
    VALUES
        ('EMP005', 'IND', 'Priya Sharma', 'priya@example.com', '2025-02-10', 'IN-G1', 'IND-CHN', 'EMP001'),
        ('EMP006', 'USA', 'Michael Jones', 'michael@example.com', '2025-06-01', 'US-G1', 'USA-NYC', 'EMP002'),
        ('EMP007', 'GBR', 'Emma Taylor', 'emma@example.com', '2025-01-15', 'UK-G1', 'GBR-LON', 'EMP003'),
        ('EMP008', 'CAN', 'Daniel Lee', 'daniel@example.com', '2025-04-12', 'CA-G1', 'CAN-TOR', 'EMP004')
) AS v(employee_number, country_code, full_name, email, date_of_joining, grade_code, location_code, manager_number)
JOIN countries c ON c.country_code = v.country_code
JOIN grades g ON g.country_id = c.id AND g.grade_code = v.grade_code
JOIN locations l ON l.country_id = c.id AND l.location_code = v.location_code
JOIN employees m ON m.employee_number = v.manager_number
    AND m.country_id = c.id;


INSERT INTO policies (
    country_id,
    location_id,
    policy_code,
    policy_name,
    version,
    description,
    effective_from
)
SELECT
    c.id,
    l.id,
    v.policy_code,
    v.policy_name,
    v.version,
    v.description,
    v.effective_from::DATE
FROM (
    VALUES
        ('IND', NULL::VARCHAR, 'LEAVE-IND', 'India Leave Policy', 1, 'Country-wide India leave policy', '2026-01-01'),
        ('IND', 'IND-CHN', 'PONGAL-LEAVE', 'Chennai Special Leave Policy', 1, 'Chennai location-specific policy', '2026-01-01'),
        ('USA', NULL::VARCHAR, 'LEAVE-USA', 'USA Leave Policy', 1, 'Country-wide USA leave policy', '2026-01-01'),
        ('GBR', NULL::VARCHAR, 'LEAVE-GBR', 'UK Leave Policy', 1, 'Country-wide UK leave policy', '2026-01-01'),
        ('CAN', NULL::VARCHAR, 'LEAVE-CAN', 'Canada Leave Policy', 1, 'Country-wide Canada leave policy', '2026-01-01')
) AS v(country_code, location_code, policy_code, policy_name, version, description, effective_from)
JOIN countries c ON c.country_code = v.country_code
LEFT JOIN locations l
    ON l.country_id = c.id
    AND l.location_code = v.location_code;


INSERT INTO holidays (
    country_id,
    location_id,
    holiday_name,
    holiday_date,
    description
)
SELECT
    c.id,
    l.id,
    v.holiday_name,
    v.holiday_date::DATE,
    v.description
FROM (
    VALUES
        ('IND', NULL::VARCHAR, 'Republic Day', '2027-01-26', 'National holiday'),
        ('IND', 'IND-CHN', 'Pongal', '2027-01-14', 'Chennai location holiday'),
        ('USA', NULL::VARCHAR, 'Independence Day', '2027-07-04', 'National holiday'),
        ('GBR', NULL::VARCHAR, 'Christmas Day', '2027-12-25', 'National holiday'),
        ('CAN', NULL::VARCHAR, 'Canada Day', '2027-07-01', 'National holiday')
) AS v(country_code, location_code, holiday_name, holiday_date, description)
JOIN countries c ON c.country_code = v.country_code
LEFT JOIN locations l
    ON l.country_id = c.id
    AND l.location_code = v.location_code;

