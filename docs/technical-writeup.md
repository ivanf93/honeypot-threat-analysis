# Technical write-up · Cowrie, MySQL, and Grafana

I built an SSH decoy to observe login and session activity and visualize trends over time. My original deployment used Cowrie for event capture, MySQL for storage, and Grafana for queries and dashboards.

## 1. Prepare the host and route connections into the decoy

I installed Ubuntu Server 20.04 LTS on a Raspberry Pi with 2 GB of RAM, configured networking, then installed Python and Cowrie.

In the original deployment I forwarded incoming TCP port 22 to Cowrie on TCP port 2222. Cowrie simulated an SSH service and recorded events from login attempts and sessions. I checked its status and logs before relying on the downstream dashboard.

![Original terminal capture showing Cowrie running](screenshots/cowrie-running.png)

## 2. Store and enrich the events

I stored timestamps, login outcomes, source metadata, and session details in MySQL. I imported a local dataset with coordinates, cities, and countries and combined it with the session records. The sprint review records adding columns as part of that join. A separate update script populated the geographic fields. Location estimates are approximate and reflect the source address seen by the decoy.

![Original MySQL console capture showing the Cowrie database](screenshots/cowrie-mysql-database.png)

## 3. Query and display the results

I used Grafana to compare login outcomes, see the most frequently observed combinations, and visualize geographic patterns. MySQL was the data source. When an update stalled, I checked the Cowrie and database logs, then verified the geographic update independently of the dashboard query.

| Login outcomes | Average session duration |
| --- | --- |
| ![Original Grafana login outcomes panel](screenshots/grafana-login-outcomes.png) | ![Original Grafana session-duration gauge](screenshots/grafana-session-duration.png) |

In the original presentation, the captured login panel shows 98% failures and the duration gauge reads 3.28. The capture does not show the duration unit, count, or time window.

![Original Grafana geographic overview, cropped to the visualization](screenshots/grafana-geographic-overview.png)

## 4. Reproduce the safe data path locally

The [setup guide](setup.md) walks through starting a loopback-only Cowrie container, running a Python aggregate exporter, creating the sample MySQL table, and querying it from Grafana. The example uses a synthetic fixture. It produces two failed logins and one success on January 1, 2026 UTC.

```sh
python3 examples/aggregate_logins.py examples/synthetic-events.jsonl /tmp/cowrie-daily.csv
cat /tmp/cowrie-daily.csv
```

The [exporter](../examples/aggregate_logins.py) derives the UTC day and outcome from each supported event and writes only the daily count. The [MySQL seed](../examples/mysql/schema.sql) creates the same counts, and the [Grafana query](../examples/grafana/login-outcomes.sql) visualizes the seeded table. The replay verifies the aggregation and visualization path without including captured credentials, raw sessions, or individual source addresses.

[Architecture diagram](architecture.md) · [Original screenshot gallery](screenshots/README.md)
