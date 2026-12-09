CREATE DATABASE IF NOT EXISTS cowrie_demo;
USE cowrie_demo;

CREATE TABLE IF NOT EXISTS daily_login_outcomes (
    day_utc DATE NOT NULL,
    outcome ENUM('failed', 'success') NOT NULL,
    attempt_count INT UNSIGNED NOT NULL,
    PRIMARY KEY (day_utc, outcome)
);

INSERT IGNORE INTO daily_login_outcomes (day_utc, outcome, attempt_count)
VALUES ('2026-01-01', 'failed', 2), ('2026-01-01', 'success', 1);
