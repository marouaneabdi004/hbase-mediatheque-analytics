# Big Data NoSQL — Apache HBase & Python Analytics

Containerized **Apache HBase 2.5.16** setup and **Python (`happybase`)** analytics pipeline for a library borrowing dataset (*Médiathèque Dar Al Kitab*).

## Tech Stack

- **NoSQL Database:** Apache HBase 2.5.16 (standalone mode + Thrift server)
- **Containerization:** Docker (`eclipse-temurin:11-jre`)
- **Analytics Client:** Python 3, `happybase`

## Data Model (`donnees/charger_mediatheque.hbase`)

- **`livres`** — Column families: `info` (title, author, year, genre, language), `stock` (`VERSIONS => 3`), `stats`
- **`adherents`** — Column families: `info`, `contact`
- **`emprunts`** — Column family: `e` (borrowing events linked to books and members)

## Project Structure

```text
hbase-mediatheque-analytics/
├── config/hbase-site.xml           # Standalone HBase configuration
├── docker/
│   ├── Dockerfile                  # Apache HBase 2.5.16 image
│   └── hbase-site.xml
├── donnees/
│   ├── adherents.csv
│   ├── livres.csv
│   ├── emprunts.csv
│   └── charger_mediatheque.hbase   # HBase shell schema & bulk load script
├── scripts/
│   ├── test_hbase.py               # Thrift connection & table check
│   └── top_livres.py               # Top 5 most-borrowed books aggregation
└── requirements.txt
```

## Quick Start

```bash
# 1. Build and start HBase container
docker build -t hbase-tp7 -f docker/Dockerfile docker/
docker run -d --name hbase-tp7 -p 16010:16010 -p 9090:9090 hbase-tp7

# 2. Start Thrift server & load dataset
docker exec -it hbase-tp7 hbase-daemon.sh start thrift
docker cp donnees/charger_mediatheque.hbase hbase-tp7:/tmp/
docker exec -it hbase-tp7 hbase shell -n /tmp/charger_mediatheque.hbase

# 3. Run Python analytics
pip install -r requirements.txt
python scripts/test_hbase.py
python scripts/top_livres.py
```
