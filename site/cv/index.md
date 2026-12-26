# Matías Agelvis — Backend Engineer

> Backend engineer Python/FastAPI with production fintech experience — FIX 4.2 market data, banking API access control, 200+ REST endpoints.

Bordeaux, France · matias@margauxsystems.com · +33 7 65 65 54 73 · https://matiasagelvis.com

Canonical: https://matiasagelvis.com/cv/
PDF: https://matiasagelvis.com/cv/Matias-Agelvis-CV-EN.pdf

---

# Summary

Backend engineer — Python, FastAPI, MySQL, RabbitMQ, Docker — with production fintech experience: rebuilt a FIX 4.2 price feed end to end and consolidated a banking API's access control. Physics-trained in modeling and discrete optimization.


# Experience

## Margaux Systems — Founder, Python Backend Engineering
*Mar 2026 – Present*

- Built and published scheduling and production-planning models in Python and MiniZinc; run direct outbound prospecting to manufacturers.


## SNAPP' — Python Backend Engineer (Contractor)
*Feb 2025 – Mar 2026*

- Took over a Spot FX price feed (FIX 4.2 over WebSocket, 56 currency pairs) where neither the inherited integration nor a vendor's rewrite attempt was salvageable, and rebuilt it against the protocol spec: codec, session lifecycle, reconnect-with-resubscription, price normalization. Single-threaded async, so message ordering stays deterministic; the feed recovers from a dropped connection on its own.
- Consolidated the access control of a banking API into one dependency: session validity, permissions (JWT scopes and DB authorizations), root perimeter, individual identity, 2FA certification and read-only state — driven by the `action:domain:privilege` code each route declares. Adding a route becomes a declaration, not a special case.
- Built 200+ REST endpoints (FastAPI, SQLAlchemy, Pydantic) and the RabbitMQ/RPC services to external banking systems, across three MySQL databases with Alembic migrations and a pytest suite.
- Co-built the request-processing engine: typed workflows, audit trail, documents, and internal messaging.

## SIAL — Laboratory Technician
*Mar 2024 – Mar 2025*

- Ran laboratory testing, sample preparation and experimental data management.

## Independent Developer
*Jul 2019 – Mar 2024*

- Shipped web applications and software tools end to end; several are listed under Selected Projects.

## RENYT Tech — Frontend Developer
*Mar 2022 – Oct 2022*

- Shipped responsive web application features with React, Next.js, TypeScript and Chakra UI.

# Education

## Universidad de los Andes — Licenciatura in Physics (5-year degree, Bac+5, cum laude)
*Mérida, Venezuela — 2018*

Mathematical modeling, computational methods and discrete optimization — applied to backend systems, data pipelines and scheduling models.

**Research Assistant — Nonlinear Dynamics Group** (2017–2018): data analysis, literature reviews, and publications.

# Skills

**Programming languages:** Python, SQL, JavaScript

**Backend:** FastAPI, asynchronous Python, REST APIs, RabbitMQ, SQLAlchemy, Alembic


**Databases & infrastructure:** MySQL, Docker, Git, Linux

**Optimization:** MiniZinc, discrete optimization, mathematical modeling, algorithms

**Spoken languages:** French (fluent), English (bilingual), Spanish (native)

**Work authorization:** France — full right to work, no employer sponsorship required

# Selected Projects


[**FIXwire**](https://matiasagelvis.github.io/Fixwire/) — FIX 4.4 session engine in Python, v1.0 on PyPI: sequence verification, real resend from a write-ahead outbox, and TCP/TLS/WebSocket transports behind one session API — 1,040 tests on Python 3.11–3.13, FIX 4.4 conformance mapped requirement-by-requirement. Apache-2.0.

[**Starisk**](https://starisk.matiasagelvis.com) — Course ratings recomputed from the most-upvoted reviews: dependency-free Python crawler and scorer, vote weighting by square root, calibrated against a human ranking (ρ = 0.70 vs 0.42). 12,000+ courses and 2,000+ guided projects indexed, 8,600+ scored from 87,000+ reviews, Astro site.
