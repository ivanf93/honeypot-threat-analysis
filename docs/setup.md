# Run my honeypot telemetry example locally

My original project recorded events with Cowrie, stored observations in MySQL, and visualized them in Grafana. This guide reproduces the main stages locally. The repository examples use synthetic data for verification.

## 1. Start a loopback-only Cowrie container

```sh
docker run --rm --name cowrie-lab -p 127.0.0.1:2222:2222 cowrie/cowrie
```

Leave that terminal open. From another terminal, run `docker logs cowrie-lab` to check startup. My original deployment used port forwarding to reach Cowrie. This replay binds the decoy only to loopback. Keep raw logs and any session recordings outside the repository.

## 2. Verify the login-event summarizer

From the repository root, use Python 3.11 or later:

```sh
python3 examples/aggregate_logins.py examples/synthetic-events.jsonl /tmp/cowrie-daily.csv
cat /tmp/cowrie-daily.csv
```

Expected output:

```csv
day_utc,outcome,count
2026-01-01,failed,2
2026-01-01,success,1
```

The summarizer reads newline-delimited Cowrie JSON. It keeps only success or failure events with timezone-aware timestamps, then groups them by UTC day. It emits no usernames, attempted passwords, IP addresses, or session text. Use the synthetic file to check the calculation independently of your running container.

## 3. Prepare the MySQL example

On a local MySQL 8 instance, seed the database using an administrator account:

```sh
mysql -u root -p < examples/mysql/schema.sql
mysql -u root -p -D cowrie_demo \
  -e 'SELECT day_utc, outcome, attempt_count FROM daily_login_outcomes ORDER BY day_utc, outcome;'
```

The second command should show the same two counts. The schema seeds the example table directly. The Python CSV export is a separate demonstration of the aggregation step.

## 4. Create the Grafana panel

1. Configure a local MySQL data source for `cowrie_demo` using an account with `SELECT` access to the example table.
2. Open the dashboard and set the time range to January 1–2, 2026 UTC, so it includes the synthetic records.
3. Add a time-series panel, select the MySQL data source, and paste the [login outcomes query](../examples/grafana/login-outcomes.sql).
4. Confirm the panel shows one success and two failures. If it is empty, check the selected time range and run the SQL query from step 3 to confirm the seed records are present.

The original geographic view used a separate lookup and aggregation step. See the [original dashboard captures](screenshots/README.md) to compare the results with my project setup.

## 5. Stop the replay

Stop the local decoy with `docker stop cowrie-lab`. The container was launched with `--rm`, so Docker removes it on exit.
