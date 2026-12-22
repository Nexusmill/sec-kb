---
id: WSTG-INPV-01
kind: test
title: Reflected Cross-Site Scripting
aliases: [reflected XSS]
status: verified
version: 1
licence_tier: green
source:
  name: OWASP Web Security Testing Guide
  url: https://wstg.owasp.org/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/01-Testing_for_Reflected_Cross_Site_Scripting.html
  license: CC BY-SA 4.0
  retrieved: '2026-12-22'
crosswalks:
  cwe: [CWE-79]
  capec: [CAPEC-74]
  owasp: [A03:2021-Injection]
  wstg: [WSTG-INPV-01]
  cve_examples: []
tactics: [initial-access, execution]
preconditions:
  - Authorised test target reflecting input into HTML/JS contexts
description: >-
  Input supplied by the attacker is immediately reflected in the response
  without context-appropriate output encoding, so a browser executes it as
  script in the victim's origin, enabling session theft, UI redress, or
  action forgery in that origin.
procedure:
  - Identify reflected parameters and the output context (HTML, attribute, script).
  - Test with a harmless unique marker, then a context-appropriate benign probe.
  - Confirm script execution in a lab browser with a non-destructive payload.
  - Record context, encoding gaps, and CSP headers.
tooling: [Burp Suite, OWASP ZAP]
detection:
  data_sources: [WAF logs, CSP violation reports, browser security logs]
  queries: ['WAF rule: script markup in reflected parameters', 'CSP report-uri violations']
mitigation:
  - Context-appropriate output encoding on every reflection
  - Content-Security-Policy as defence in depth (not a substitute for encoding)
  - HttpOnly/Secure/SameSite cookie attributes
worked_example:
  lab: containers/web-xss-lab (planned; authorised local target only)
  notes: Lab-only; use harmless alert-free probes that set a local flag.
references:
  - title: OWASP WSTG - Testing for Reflected Cross-Site Scripting
    url: https://wstg.owasp.org/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/01-Testing_for_Reflected_Cross_Site_Scripting.html
    license: CC BY-SA 4.0
  - title: 'CWE-79: Improper Neutralization of Input During Web Page Generation'
    url: https://cwe.mitre.org/data/definitions/79.html
training:
  safe_for_sft: true
  topics: [web, xss, input-validation]
---

## Description
See frontmatter. Hand-written paraphrase of WSTG INPV-01 (CC BY-SA 4.0).

## Detection
WAF + CSP report-uri monitoring.

## Mitigation
Output encoding per context; CSP; hardened cookies.
