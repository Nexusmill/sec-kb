---
id: WSTG-INPV-05
kind: test
title: SQL Injection
aliases: [SQLi]
status: verified
version: 1
licence_tier: green
source:
  name: OWASP Web Security Testing Guide
  url: https://wstg.owasp.org/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection.html
  license: CC BY-SA 4.0
  retrieved: '2026-12-22'
crosswalks:
  cwe: [CWE-89]
  capec: [CAPEC-7]
  owasp: [A03:2021-Injection]
  wstg: [WSTG-INPV-05]
  cve_examples: []
tactics: [initial-access, execution]
preconditions:
  - Authorised test target with a database-backed parameter
  - Ability to submit crafted input and observe responses/errors
description: >-
  An application is vulnerable when attacker-controlled input is concatenated
  into SQL statements instead of being passed as bound parameters, letting the
  input change the query's structure (logic, UNION extraction, or stacked
  statements) rather than being treated as data.
procedure:
  - Map parameters (GET/POST/headers/cookies) and baseline responses.
  - Probe with benign syntax probes; observe error/boolean/time differences.
  - Confirm with a controlled, low-impact proof (e.g. a tautology vs. a
    contradictory condition) in an authorised lab only.
  - Record affected parameter, response evidence, and remediation.
tooling: [Burp Suite, sqlmap, OWASP ZAP]
detection:
  data_sources: [WAF logs, application query logs, database audit logs]
  queries:
    - 'WAF rule: SQL syntax in request parameters'
    - 'DB audit: unexpected UNION/stacked statements'
mitigation:
  - Use parameterised queries / prepared statements everywhere
  - Apply least-privilege database accounts (no DDL from web tier)
  - Validate input against an allow-list where the domain permits
worked_example:
  lab: containers/web-sql-lab (planned; authorised local target only)
  notes: Use a deliberately vulnerable local app; never test third-party systems without authorisation.
references:
  - title: OWASP WSTG - Testing for SQL Injection
    url: https://wstg.owasp.org/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection.html
    license: CC BY-SA 4.0
  - title: 'CWE-89: Improper Neutralization of Special Elements in SQL Commands'
    url: https://cwe.mitre.org/data/definitions/89.html
training:
  safe_for_sft: true
  topics: [web, injection, input-validation]
---

## Description
See frontmatter. Hand-written paraphrase of WSTG INPV-05 (CC BY-SA 4.0);
no WSTG text is copied verbatim.

## Preconditions
Authorised target; a database-backed parameter.

## Procedure (authorised lab only)
Baseline, probe, confirm with a tautology/contradiction pair, record evidence.

## Detection
WAF + DB audit logs; alert on SQL syntax in parameters and anomalous query shapes.

## Mitigation
Parameterised queries, least-privilege DB accounts, allow-list validation.
