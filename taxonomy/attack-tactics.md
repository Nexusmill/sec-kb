# ATT&CK tactics (Enterprise)

Phase names as stored in dossier `tactics` fields (from STIX `kill_chain_phases`).
Full ingested set: `taxonomy/attack-index.md` (generated).

| Tactic | Meaning (short) |
|---|---|
| reconnaissance | Gather info on a target before any contact |
| resource-development | Build infrastructure/resources for later use |
| initial-access | First foothold on the target |
| execution | Run adversary code/commands |
| persistence | Stay logged in across restarts/reboots |
| privilege-escalation | Gain higher-privileged access |
| defense-evasion | Hide activity / evade detection |
| credential-access | Steal credentials |
| discovery | Learn about the internal environment |
| lateral-movement | Move between systems |
| collection | Gather target data for exfiltration |
| command-and-control | Communicate with the victim |
| exfiltration | Steal data out |
| impact | Disrupt, destroy, or manipulate |

Notes: `stealth` appears in older STIX `kill_chain_phases` (pre-tactic naming in some
objects); normalise to the 14 tactics above when verifying drafts. `x-mitre-is-subtechnique`
dossiers inherit their parent technique's tactics via STIX phases already.
