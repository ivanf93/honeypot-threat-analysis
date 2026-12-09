# Cowrie telemetry architecture

I built this pipeline to study SSH decoy activity over time.

```mermaid
flowchart LR
    A[Incoming SSH on TCP 22] -->|Forward to TCP 2222| B[Cowrie SSH decoy]
    B -->|Login and session events| C[(MySQL)]
    D[Local geolocation lookup] -->|Geographic enrichment| C
    C -->|Dashboard queries| E[Grafana]
    E --> F[Event trends, outcomes, and geographic summaries]
```

## Original deployment

1. **Connection handling.** I forwarded incoming TCP port 22 to the Cowrie listener on TCP port 2222. Cowrie presented a decoy SSH service and recorded login attempts and session activity.
2. **Storage.** I used MySQL to store login timestamps, outcomes, source metadata, and session details. This let me group events over time and compare successful and failed logins.
3. **Enrichment.** I used a local geographic lookup and an update script to populate geographic fields for the map. A geographic result is an approximate location associated with a source address.
4. **Visualization.** In Grafana, I queried MySQL to show login trends and outcomes, frequently attempted combinations, and geographic distribution. I used the Cowrie and database logs to troubleshoot data updates.

## Original screenshots

![Cropped Grafana geographic dashboard from my sprint review](screenshots/grafana-geographic-overview.png)

![MySQL console showing the Cowrie database](screenshots/cowrie-mysql-database.png)

The [screenshot gallery](screenshots/README.md) includes the Cowrie startup capture. The [local setup guide](setup.md) walks through a replay with synthetic records.
