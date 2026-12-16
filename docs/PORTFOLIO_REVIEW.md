# Portfolio/source security review - 16 December 2026

## High: exposed WHO client secret (owner action still required)

The previously tracked .env contained a non-placeholder ICD_CLIENT_SECRET.
The file is deleted from the current tree, ignored runtime configuration is
documented, and the example has blank owner-supplied client credentials. The
credential's validity was not tested. The account owner must revoke/rotate it;
historical Git copies remain exposed until a separately coordinated cleanup.
No claim of provider revocation or rewritten history is made. No raw credential
or client identifier is reproduced in this report.

A targeted scan of 7,038 reachable historical blobs found the known WHO secret
only at the historical .env path. No matching common provider-token, AWS access
key or private-key header was found elsewhere. This is a pattern scan, not proof
that every possible secret format is absent.

## Medium: mock authentication and demonstration data boundaries

The API previously issued/accepted a public mock token without a deployment
guard and used credentialed wildcard CORS. Mock issuance/protected routes now
require explicit NAMASTE_DEMO_MODE=true; otherwise they fail closed. CORS uses
local origins with credentialed wildcard access removed, and the local launcher
binds to loopback. This does not implement real ABHA authentication, per-user
patient isolation or production clinical security. Use synthetic data only.

Token values and uploaded bundle bodies are no longer written by their former
audit statements. Existing generated audit logs/bytecode were removed from Git
tracking. Old commits/clones are not represented as erased.

## Local verification

Four safety regressions pass: default-disabled mock issuance; disabled-mode
rejection of the known demo token; invalid-token rejection/explicit demo-mode
issuance; and arbitrary-origin CORS rejection. A separate local workflow ingested
the bundled 50-row synthetic CSV, returned a 50-concept CodeSystem-style resource
and served synthetic analytics. No WHO API call, ABHA login, real patient record
or cloud deployment was used. These are not FHIR-conformance or clinical tests.

Remaining boundaries: all main-runtime ICD mappings/sync are mocks, FHIR
compliance has not been independently certified, live Ministry deployment is not
established, exact terminology/document permissions need upstream verification,
and owner credential rotation/history coordination remain outstanding.
