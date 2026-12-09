# Honeypot Threat Analysis

![Honeypot Threat Analysis](assets/banner.svg)

**Ivan Blagoev · Individual project**

I built a Cowrie SSH honeypot on a Raspberry Pi and used MySQL and Grafana to answer three questions about the traffic it saw: how often logins succeeded, how long sessions lasted, and where connections appeared to originate.

## Grafana dashboard

| Login outcomes | Average session duration |
| --- | --- |
| ![Original Grafana pie chart with failure and success categories](docs/screenshots/grafana-login-outcomes.png) | ![Original Grafana average session duration gauge reading 3.28](docs/screenshots/grafana-session-duration.png) |

These are separate crops from the dashboard in my original project presentation. The login panel displays **98% failures** in the captured view. The duration gauge displays **3.28**. The screenshot does not show the time window, the sample count, or the duration unit.

![Original Grafana map showing approximate geographic distribution of activity](docs/screenshots/grafana-geographic-overview.png)

The map comes from my sprint review. It shows the geographic visualization area without individual source records. IP-derived geography is approximate.

## How I built it

1. **Prepare the host.** I installed Ubuntu Server 20.04 LTS on a Raspberry Pi with 2 GB of RAM. I configured networking and installed Python and Cowrie.
2. **Route SSH to Cowrie.** In the original deployment I forwarded incoming TCP port **22** to the Cowrie listener on **2222**. Cowrie presented the SSH decoy and captured login attempts and session activity.
3. **Store and enrich events.** MySQL stored the event data used for dashboard queries. To build the map, I imported a geographic dataset with coordinates, cities, and countries, then joined that information with session records. The sprint review documents adding columns during that process.
4. **Build the Grafana panels.** I connected Grafana to MySQL and developed views for login outcomes, average session duration, frequently attempted combinations, and geographic distribution. I used the Cowrie and database logs to troubleshoot data updates.

```mermaid
flowchart LR
    A[Incoming SSH on TCP 22] -->|Forward to TCP 2222| B[Cowrie on Raspberry Pi]
    B -->|Login and session events| C[(MySQL)]
    D[Local geographic dataset] -->|Join with session records| C
    C --> E[Grafana]
    E --> F[Outcomes, duration, and map]
```

[Technical write-up](docs/technical-writeup.md) · [Architecture notes](docs/architecture.md) · [Original screenshot gallery](docs/screenshots/README.md)

## Local replay

The [setup guide](docs/setup.md) covers a loopback-only Cowrie container, a Python log summarizer, and a synthetic MySQL and Grafana example. The replay verifies daily login counts independently of the original deployment.

```sh
python3 examples/aggregate_logins.py examples/synthetic-events.jsonl /tmp/cowrie-daily.csv
cat /tmp/cowrie-daily.csv
```

The fixture produces two failed attempts and one success. The dashboard captures above are from the original project. Those counts come from the separate synthetic replay.
