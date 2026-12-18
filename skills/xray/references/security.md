# Security

Start with a threat model, then check code. A pattern search alone misses the worst problems, which are usually missing checks.

## 1. Threat model

Answer four questions: what are we working on, what can go wrong, what will we do about it, and did we do a good enough job?

Use the diagram from step 2. It must show processes, data stores, data flows, external parties and **trust boundaries** (where data or control passes between parties that trust each other less). Then list:

- **What is worth stealing or breaking:** credentials, customer data, code, money, the ability to run commands
- **Who might try:** anonymous internet user, signed-in user, another tenant, a web page open in the user's browser, a local process, a malicious file or repo, a compromised dependency, content read by an AI agent

At each boundary, ask about spoofing, tampering, denial of actions, information leaks, denial of service and gaining extra rights (STRIDE). Follow the riskiest paths through the code.

## 2. What to check

| Area | Questions |
|---|---|
| Access control | Is every route, message, job and file path checked on the server? Can one user reach another's data by changing an id? Is the default to deny? |
| Sign-in and sessions | How are tokens created, stored, expired and revoked? Are comparisons constant-time and attempts limited? |
| Input | Is data validated where it enters? Does it reach SQL, a shell, HTML, a template, a path, a URL fetch (SSRF) or a deserialiser unsafely? |
| Files | Traversal, symlinks, archive extraction, size limits, unsafe types? |
| Web | XSS, CSRF, CORS, CSP, WebSocket origin checks, frames? |
| Secrets | In the repo, git history, logs, crash reports, client bundles or URLs? Is there a way to rotate them? |
| Cryptography | Standard libraries, current algorithms, unique nonces, safe key storage? |
| Configuration | Debug modes, public storage, wide cloud permissions, unsafe defaults, services listening beyond localhost? |
| Supply chain | Lockfile used in CI, known vulnerabilities, install scripts, pinned CI actions, CI token rights, signed releases and updates? |
| Errors and logs | Do failures deny access? Are security events recorded, without sensitive data, and does someone see them? |
| Privacy | What is collected, kept and shared? Can it be deleted? |

### Only where it applies

- **Local servers and desktop apps:** any website can send requests to localhost. Check Host and Origin, the token, and DNS rebinding. For Electron: context isolation, sandbox, Node access, navigation, `openExternal` and IPC senders.
- **Multi-tenant services:** tenant limits on every query, cache key, queue, file and background job.
- **AI agents and tools:** treat all model output and everything the model reads as untrusted. Check what a prompt injection could reach: commands, files, secrets, outgoing network. Are risky actions approved by a person, and does the approval show exactly what will run?
- **Mobile:** secure storage, deep links, what appears in notifications.

## 3. Report

Each finding needs the attacker, the starting position, the path through the code and the result. State the conditions honestly: an issue that needs control of the user's machine already is rarely High.

A dependency alert is a finding only if the vulnerable code can be reached, or the risk is stated as unknown. Read-only audits (`npm audit`, `pnpm audit`) send the dependency list to a registry, so check that this is acceptable for a private project.

Respond to each threat in one of four ways: reduce it, remove it, transfer it or accept it. Record accepted risks with the reason. Suggest a test that would catch the problem if it came back.

For depth in one area, use the matching OWASP ASVS 5.0 chapter. For a last check for gaps, use the OWASP Top 10:2025: access control, misconfiguration, supply chain, cryptography, injection, insecure design, authentication, integrity, logging and alerting, and handling of exceptional conditions.

This is a design and code review, not a penetration test. Say so in the report.

Sources: [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/), [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/tree/master/5.0/en), [OWASP Top 10:2025](https://top10.owasp.org/2025/)
