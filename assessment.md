#Take‑Home Assessment - Location Data

## Important: Time Expectations

**Time limit**: 4–6 hours maximum

This is **not** a test of how much code you can write in 6 hours. We understand that's not enough time to build a complete, production-ready system.

**What we expect**:
- Working prototype demonstrating your core algorithm and approach
- Clear documentation of your design decisions
- **If you can't implement everything**: Document your plan, architecture, and approach for the parts you didn't have time to build

**Important: Design thinking over complete implementation**:
- If something is complex or time-consuming to implement, **leave a note** describing:
  - **How** you would resolve the problem
  - **What approach or direction** you would take
  - **Why** you chose that solution
- We value well-reasoned design decisions and documentation over rushed code

**What we're evaluating**:
- **System architecture and production scaling thinking**
- **Technical design decisions and tradeoffs**
- **How you approach complex distributed systems**
- **Your ability to design for massive scale (billions of records daily, thousands of files per day)**
- Code quality of what you do implement

**Please do not spend more than 6 hours on this**. We value your time.

---

## Overview
Design and implement an ETL pipeline that ingests mobile location pings from CSV files, transforms them into meaningful visit records (stays and pass-bys), stores the results in a queryable database, and provides an API layer for accessing the data.

**Environment**: Local development (sample data provided)  
**Production context**: System will eventually process **billions of pings daily** across ~8-10 thousand files per day  
**Tools allowed**: Any language, database, cloud architecture, and AI assistants

---

## Problem Statement

You're building the core of a location analytics platform. Raw mobile device pings arrive as CSV files-each ping is a single timestamped coordinate. However, raw pings alone aren't useful for analytics. 

**Your main challenge**: Transform millions of individual pings into **meaningful grouped records** that represent real-world behavior:

- **Stay events**: When a device remains in roughly the same location for a period of time (e.g., home, work, shopping)
- **Pass-by events**: When a device briefly passes through a location without stopping

Additionally, for stays, you need to detect the **type of stay** based on behavioral patterns. You define the taxonomy of stay types (e.g., home, work, retail, etc.) and the logic to classify them.

The key insight: A person visiting a coffee shop for 20 minutes generates dozens of GPS pings. Your pipeline should collapse those into a single "stay" record with start time, end time, location, and inferred stay type.

### Your goals:
1. Design and implement the ping grouping logic
2. Detect stay vs pass-by behavior
3. Classify the type of stay (you define the taxonomy)
4. Store processed visit records in a database
5. Design an API/query layer for accessing the data
6. Architect a solution that can scale to production (billions of pings daily)

---

## Data Specification

### Input Format
We'll provide CSV files with the following columns:

| Column         | Type      | Required | Description                              |
|----------------|-----------|----------|------------------------------------------|
| `device_id`    | string    | Yes      | Unique device identifier                 |
| `ts_utc`       | timestamp | Yes      | ISO-8601 UTC timestamp (e.g., 2025-09-15T12:34:56Z) |
| `latitude`     | float     | Yes      | Valid range: -90 to 90                   |
| `longitude`    | float     | Yes      | Valid range: -180 to 180                 |
| `accuracy_m`   | float     | No       | Location accuracy in meters              |

**Note**: Some nullable columns may be missing entirely from files. Handle this gracefully.

### Sample Data
We provide **1 CSV file** in the `assessment/` directory:
- `raw_pings.csv`

This file contains:
- Multiple devices over several days
- Realistic patterns (home/work commutes, shopping trips, etc.)

---

## Requirements

### Part 1: ETL Pipeline Implementation (Requires Code)

Build a working ETL pipeline that demonstrates your core approach:

**Data Ingestion**:
- Read CSV files containing raw pings
- Handle data quality issues (invalid coordinates, timestamps, nulls, duplicates)
- Track which source files have been processed

**Ping Grouping Algorithm** (Core Challenge):
- Transform individual pings into visit records
- Classify visits as `stay` or `pass_by`
- Output: Visit records with start/end timestamps, location, type, and duration
- Document your approach, thresholds, and design decisions
- **Hint**: Consider using H3 hexagons for spatial indexing and location representation

**Stay Classification**:
- Implement basic classification for 2-3 types from: home, work, retail, dining, other
- Use simple pattern recognition (duration, time of day, frequency)

**What we want to see**: Working code that demonstrates your algorithm and approach on the sample data.

### Part 2: Database Architecture (Design & Schema)

Design the database layer that will store processed visit records (not raw pings):

**Schema Design**:
- Visit records with all derived attributes
- Supporting tables for classification and metadata
- Pipeline tracking and data lineage

**Architecture Decisions to Document**:
- **Database Technology**: What will handle billions of records daily efficiently?
- **Partitioning Strategy**: How will you partition for optimal performance?
- **Indexing Strategy**: What indexes support your query patterns?
- **Query Performance**: How will you ensure sub-second response times?
- **Incremental Processing**: How will you handle daily data ingestion?

**What we want to see**: Table schema and documentation of your architectural choices.

### Part 3: API/Query Layer (Design)

Design how users will access the processed data.

**Required: Provide examples for these 2 core use cases**:

**Use Case 1: Location Analytics & Heatmap Data**  
Query for location analytics within a geographic area and time range

**Use Case 2: Device Journey & Visit Details**  
Retrieve a device's journey (sequence of visits) and analyze specific location details

**What we want to see**: Query syntax (SQL, REST API, etc.) and example responses.

**Example API Patterns** (for reference):

```bash
# Use Case 1: Location Analytics & Heatmap Data
GET /api/map/data?start_date=2024-01-01&end_date=2024-01-31&west=-87.7&east=-87.5&south=41.8&north=42.0&movement_type=stay&min_visits=5

# Use Case 2: Device Journey & Visit Details  
GET /api/analytics/hex/{hex_id}/details
POST /api/analytics/location
{
  "location": {"lat": 41.8781, "lng": -87.6298},
  "h3_resolution": 12
}
```

**Expected Response Format**:
```json
{
  "status": "success",
  "data": {
    "hex_id": "8a2a1072b59ffff",
    "total_pings": 1250,
    "unique_devices": 45,
    "avg_duration_s": 1800,
    "stay_count": 23,
    "passby_count": 12,
    "earliest_visit": "2024-01-01T08:00:00Z",
    "latest_visit": "2024-01-31T18:30:00Z"
  }
}
```

### Part 4: Production System Architecture (Design)

Design the production architecture for a system that processes **billions of pings daily from ~8-10 thousand files per day**.

**What to include**:
- **ETL Pipeline Architecture**: Orchestration, parallel processing, failure handling
- **Database & Storage**: Technology choice, partitioning, indexing, scaling strategy
- **API & Query Layer**: Real-time queries, caching, optimization
- **Infrastructure**: Cloud architecture, compute scaling, cost optimization
- **Scaling Strategy**: How the system grows from 1M to 1B to 10B+ pings

**What we want to see**: 
- Comprehensive architecture document with diagrams
- Clear explanation of technology choices and tradeoffs
- How the system scales from prototype to production

**Example questions to consider** (not all required, use as inspiration):

*ETL Pipeline:*
- How will you process thousands of files daily in parallel?
- What orchestration system will you use (Airflow, Prefect, etc.) and why?
- How will you handle partial failures and data consistency?
- What's your strategy for processing new files incrementally vs. full reprocessing?
- How will you track which files have been processed?
- How will you handle the "cold start" problem with thousands of files?

*Database & Storage:*
- What database technology and why (ClickHouse, BigQuery, PostgreSQL, etc.)?
- How will you partition data for optimal query performance?
- What indexing strategies will you use for different query patterns?
- How will you handle data retention and archival at scale?
- What's your backup and disaster recovery plan?
- How will you ensure query performance stays sub-second as data grows?

*Scaling & Performance:*
- How does your system scale from 1M to 1B to 10B+ pings?
- What are the key bottlenecks and mitigation strategies?
- How will you balance processing speed vs. cost?
- What's your strategy for handling peak vs. normal processing loads?
- How will you optimize for both batch processing and real-time queries?

*API & Query Layer:*
- How will you serve real-time analytics queries?
- What caching strategies will you implement?
- How will you handle concurrent users and rate limiting?
- What's your approach to query optimization?

*Operations & Reliability:*
- How will you monitor system health and detect issues early?
- What's your observability strategy (metrics, logs, traces)?
- How will you debug performance bottlenecks?
- How will you ensure system reliability and handle failures?
- What's your data quality validation strategy?

*Future-Proofing:*
- How will your architecture adapt to 10x data growth?
- What's your strategy for adding new data sources or processing requirements?
- How will you handle evolving query patterns and user requirements?

---

## Deliverables

Please submit a GitHub repository (or zip file) containing:

### 1. ETL Pipeline Codebase
- Working ETL pipeline with ping grouping algorithm
- Stay classification implementation
- Well-organized code structure with comments
- Sample output demonstrating results on provided data

### 2. Database Design
- Table schema
- Documentation of design decisions (technology choice, partitioning, indexing)
- Setup instructions

### 3. API/Query Design
- Examples for the 2 core use cases
- Query syntax and expected response formats
- Design rationale

### 4. Production Architecture Document
Your comprehensive system design covering:
- **ETL Pipeline Architecture**: Orchestration, parallel processing, failure handling
- **Database Architecture**: Technology, partitioning, indexing, scaling strategy
- **API Layer**: Caching, rate limiting, query optimization
- **Infrastructure**: Cloud architecture, cost optimization, monitoring
- **Scaling Strategy**: How the system grows from prototype to billions of records daily
- **Include diagrams** showing data flow and system components

### 5. Algorithm Documentation
- Ping grouping approach with thresholds and justification
- Stay classification logic
- Example walkthrough: how pings become visits

### 6. README.md
- Setup and execution instructions
- What's implemented vs designed
- Known limitations and trade-offs

---

## Constraints & Guidance

### What's Required
At minimum, we expect:
- **ETL Pipeline Code**: Working prototype of ping grouping + basic stay classification (2-3 types)
- **Database Design**: Table schema and design documentation
- **API Design**: Query examples
- **Production Architecture Document**: Comprehensive system design
- Clear documentation of decisions and tradeoffs

### What's Flexible
- How much you implement vs document
- Programming language and tools
- Database technology choices
- Specific algorithm approach
- Infrastructure and cloud provider choices

### Managing Time (4–6 hours)

**Suggested priority order**:
1. **Hours 1-2**: ETL Pipeline - Core grouping algorithm implementation
2. **Hour 3**: Stay classification + Database schema design
3. **Hour 4**: API/query design examples
4. **Hours 5-6**: **Production architecture document** 

**If you run out of time**:
- **Prioritize: Production architecture document over implementation completeness**
- Document your plan for unimplemented parts
- Focus on demonstrating your **system design and scaling thinking**
- Explain architectural tradeoffs and what you would build next
- **The architecture document is more important than perfect code**
___

## Questions?
If any requirement is unclear, make a reasonable assumption and document it. Part of the assessment is seeing how you handle ambiguity.

Good luck! We're excited to see your approach.

