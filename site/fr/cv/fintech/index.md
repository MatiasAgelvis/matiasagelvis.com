# Matías Agelvis — Ingénieur Backend — Systèmes Financiers

> Ingénieur backend spécialisé en systèmes financiers : intégration FIX 4.2, contrôle d'accès bancaire, Python asynchrone et APIs.

Bordeaux, France · matias@margauxsystems.com · +33 7 65 65 54 73 · https://matiasagelvis.com

Canonical: https://matiasagelvis.com/fr/cv/fintech/
PDF: https://matiasagelvis.com/fr/cv/fintech/Matias-Agelvis-CV-Fintech.pdf

_Targeted variant — noindex, not listed on the site._

---

# Résumé



Ingénieur backend spécialisé en systèmes financiers. Sur une plateforme bancaire, j'ai reconstruit une intégration FIX 4.2 en production (56 paires de devises) et unifié le contrôle d'accès — sessions, permissions, 2FA.

# Expérience

## Margaux Systems — Fondateur, Ingénierie backend Python
*Mar 2026 – Présent*

- R&D indépendante en recherche opérationnelle : modélisation d'ordonnancement et de planification de production en Python et MiniZinc, documentée par des études de cas publiées ; prospection directe auprès d'industriels.

## SNAPP' — Ingénieur Backend Python (Contractuel)
*Fév. 2025 – Mar. 2026*

- Repris un flux de change au comptant (FIX 4.2 sur WebSocket, 56 paires) dont ni l'intégration existante ni la réécriture d'un prestataire n'étaient exploitables, et reconstruit à partir de la spécification : codec, cycle de vie des sessions, reconnexion avec réabonnement, normalisation des prix. Architecture asynchrone mono-thread, pour que l'ordre des messages reste déterministe ; le flux se rétablit seul après une coupure.
- Fusionné le contrôle d'accès d'une API bancaire en une dépendance unique : validation de session, permissions (scopes JWT et autorisations en base), périmètre de comptes, identité, 2FA et sessions en lecture seule — à partir du code « domaine:action:privilège » déclaré par chaque route. Ajouter une route devient une déclaration, pas un cas particulier.
- Développé plus de 200 endpoints REST (FastAPI, SQLAlchemy, Pydantic) et les services RabbitMQ/RPC vers les systèmes bancaires, sur trois bases MySQL avec migrations Alembic et suite de tests pytest.
- Implémenté les endpoints et le transport des données de positions et transactions titres (Swissquote, Moventum) et des taux BCE : ORM, migrations, REST et RabbitMQ vers la plateforme de l'établissement.

## SIAL — Technicien de Laboratoire
*Mar 2024 – Mar 2025*


## Développeur Indépendant
*Juil. 2019 – Mar. 2024*

- Applications web puis outils logiciels, en autodidacte ; plusieurs figurent dans les projets sélectionnés.

## RENYT Tech — Développeur Frontend
*Mar 2022 – Oct 2022*

- Applications web en React, Next.js et TypeScript.


# Formation

## Universidad de los Andes — Licenciatura en Física (5 ans, cum laude)
*Mérida, Venezuela — 2018*

Formation en modélisation mathématique et méthodes computationnelles ; passage vers l'ingénierie logicielle via plus de 70 cours en autodidacte : algorithmique, architecture, compilateurs, optimisation discrète et machine learning.

**Assistant de recherche — Groupe Dynamique Non Linéaire** (2017–2018) : analyse de données et publications.

# Compétences

**Langages :** Python, SQL, JavaScript/TypeScript, C++

**Backend :** FastAPI, Python asynchrone, APIs REST, RabbitMQ, SQLAlchemy, Alembic

**Bases de données & infrastructure :** MySQL, Docker, Git, Linux

**Optimisation :** MiniZinc, optimisation discrète, modélisation mathématique, algorithmes

**Langues :** Français (courant), Anglais (bilingue), Espagnol (langue maternelle)

**Autorisation de travail :** France — droit de travailler sans démarche de l'employeur

# Projets Sélectionnés

[**FIXwire**](https://matiasagelvis.github.io/Fixwire/) — Moteur de session FIX 4.4 en Python, v1.0 sur PyPI : vérification des séquences, renvoi réel depuis un outbox persistant et transports TCP/TLS/WebSocket derrière une seule API de session — 1 040 tests sur Python 3.11–3.13, matrice de conformité FIX 4.4 exigence par exigence. Apache-2.0.

[**Starisk**](https://starisk.matiasagelvis.com) — Notes de cours recalculées à partir des avis les mieux votés : crawler et scoring Python sans dépendances, pondération par racine du nombre de votes, calibrée contre un classement humain (ρ = 0,70 contre 0,42). 12 000+ cours et 2 000+ projets guidés indexés, 8 600+ notés à partir de 87 000+ avis, site Astro.
