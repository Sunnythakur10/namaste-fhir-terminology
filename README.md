# NAMASTE–FHIR Terminology Mapping Demo

**Creator and lead developer: Sarthak Kulkarni. Original application code: MIT. Supplied references, official terminology, unapproved historical contributor text and external dependencies are not covered by that code grant.** See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [proposal #5](https://github.com/Sunnythakur10/namaste-fhir-terminology/pull/5).

A Smart India Hackathon prototype created and built by Sarthak Kulkarni,
connecting a small synthetic
NAMASTE-style dataset with demonstration ICD mappings and FHIR-shaped resources.
This is **not an operational Ministry service, certified FHIR implementation,
clinical coding tool or real ABHA/OAuth integration**.

## Implemented work

The FastAPI demonstration includes CSV ingestion, terminology lookup/fuzzy
search/autocomplete, translation, CodeSystem/ConceptMap/ValueSet-style responses,
bundle handling and synthetic morbidity visualizations. The frontend includes
terminology, conversion and scenario/demo screens. The active API's ICD mapping
table and synchronization function are mock implementations.

The separate `icd11_client.py` contains an optional WHO API client. Its presence
does not mean the main demo performs authoritative WHO mappings or that a live
WHO lookup was verified. Never use the demonstration equivalences for clinical,
insurance or public-health decisions.

## Local synthetic-data demonstration

Use Python 3.10+ and an isolated environment:

```sh
python -m pip install -r requirements.txt
# Copy .env.example to ignored .env and explicitly enable NAMASTE_DEMO_MODE=true.
python main.py
```

The launcher binds only to `127.0.0.1:8000`. Mock token issuance and protected
demo routes are disabled unless `NAMASTE_DEMO_MODE=true`. The published mock token
is a synthetic-demo convention, not an authentication secret or real ABHA token.
Do not expose this demo to the public Internet or load real patient data.
CORS defaults to the local application origins; credentialed wildcard CORS was removed.

For optional WHO lookups, supply your own `ICD_CLIENT_ID` and
`ICD_CLIENT_SECRET` only in server-side environment configuration. Both template
fields are blank. Never put a WHO client secret into frontend JavaScript or Git.

## Credentials and data handling

A non-placeholder WHO client secret was found in the previously tracked `.env`.
The file is removed from the current tree and future runtime files are ignored.
**The credential owner must revoke/rotate the exposed secret.** Deleting a file
does not revoke it or erase its historical Git copies. Revocation and a
coordinated history cleanup are not claimed complete.

Token values and uploaded bundle bodies are no longer copied into audit messages.
Old generated audit logs/bytecode were removed from current Git tracking.
This does not establish deletion from earlier commits or other clones.

## Credits, rights and validation

Sarthak Kulkarni contributed UI organization, conversion/demo integration and
review/merges of AI-assisted enhancements. Other contributors and source standards
are listed in [CREDITS.md](CREDITS.md). NAMASTE, ICD and FHIR are externally
developed terminologies/standards; the team did not author them.

The four local safety regressions pass: disabled-by-default mock access,
rejection of the public demo token when disabled, explicit demo-mode behavior
and rejection of an arbitrary CORS origin. These tests establish software
behavior, not clinical validity, full FHIR conformance or security of a deployment.

Public repository visibility is preserved. Third-party code, terminology,
reference documents and data retain their own terms; see [LICENSES.md](LICENSES.md).
Historical Ministry-facing presentations are demo material and do not establish
an actual government deployment or approval.

## Public project overview and QR card

Read the [public project overview](https://combustrrr.github.io/project-overviews/namaste-fhir/) or use the
[QR card and downloadable summary](docs/portfolio/README.md). Source-code
visibility, application licences and third-party rights remain unchanged.

## Team code licence and external materials

A scoped MIT application-code licence was adopted by owner Sunny Thakur in PR #5. The recorded grant covers approving contributors' original code; no consent is invented for excluded materials. External references, official terminology, dummy/generated datasets and dependencies retain separate ownership; see THIRD_PARTY_NOTICES.md and docs/PERMISSIONS.md. Supplied third-party material is not claimed as our original work.
