---
id: WSTG-ATHZ-01
kind: test
title: Testing for Broken Access Control
aliases: [IDOR, broken access control]
status: verified
version: 1
licence_tier: green
source:
  name: OWASP Web Security Testing Guide
  url: https://wstg.owasp.org/latest/09-Authorization/
  license: CC BY-SA 4.0
  retrieved: '2026-12-22'
crosswalks:
  cwe: [CWE-284, CWE-862]
  capec: [CAPEC-7]
  owasp: [A01:2021-Broken Access Control]
  wstg: [WSTG-ATHZ-01]
  cve_examples: []
tactics: [privilege-escalation, collection]
preconditions:
  - Two authorised test accounts at different privilege levels
  - Mappable object/endpoint identifiers
description: >-
  Access-control checks are missing or inconsistent, so a lower-privileged
  user can reach objects or functions intended for others by changing IDs,
  paths, or method/role flags. The flaw is in enforcement, not in
  authentication alone.
procedure:
  - Enumerate functions and object IDs as the low-privilege account.
  - Replay the same requests as low- and high-privilege users; diff responses.
  - Test horizontal (peer) and vertical (privilege) escalation in a lab.
  - Record endpoint, role pair, and response evidence.
tooling: [Burp Suite, OWASP ZAP]
detection:
  data_sources: [application authorization audit logs, WAF logs]
  queries: ['AuthZ denials spiking per user', 'Object access outside owning role']
mitigation:
  - Enforce authorization on the server for every request (deny by default)
  - Centralise access checks; avoid client-side-only enforcement
  - Use indirect, non-enumerable object references plus server-side ownership checks
worked_example:
  lab: containers/web-authz-lab (planned; authorised local target only)
  notes: Two test accounts on a local app only.
references:
  - title: OWASP WSTG - Authorization Testing
    url: https://wstg.owasp.org/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/
    license: CC BY-SA 4.0
  - title: OWASP Top 10 2021 - A01 Broken Access Control
    url: https://owasp.org/Top10/2021/A01_2021-Broken_Access_Control/
    license: CC BY-SA 4.0 (linked only; no Top 10 text paraphrased)
training:
  safe_for_sft: true
  topics: [web, authorization, access-control]
---

## Description
See frontmatter. Hand-written paraphrase of WSTG Authorization Testing
(CC BY-SA 4.0); the OWASP Top 10 entry is a cross-reference link only.

## Detection
Authorization audit logs; anomaly alerts on cross-role object access.

## Mitigation
Server-side deny-by-default checks on every request.
