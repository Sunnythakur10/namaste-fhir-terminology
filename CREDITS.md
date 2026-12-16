# Team, standards and external resources

## Project creator and application authorship

**Sarthak Kulkarni is the project creator and lead developer.** He confirmed
on 16 December 2026 that he created and built the original NAMASTE-FHIR
application. His work is not limited to the UI commits visible under one account.

The repository is hosted under Sunny Thakur's GitHub account. Repository/account
ownership and project authorship are separate; hosting the repository does not
by itself establish who designed or built the application. Sunny's merge of the
licence PR is recorded as a repository-administration action, not as proof of
original application authorship.

Git records Sunny Thakur / `Sunnythakur10`, `MemoCode101`, Sarthak Prasad Kulkarni
and `copilot-swe-agent[bot]`. Those records and actual contributor credits are
preserved; account/commit labels alone are not used to infer exclusive ownership
or a complete division of development work. AI-assisted contributions remain
identified. External standards, terminology, supplied documents and libraries
are not claimed as Sarthak's original work.

## Standards and services

- [HL7 FHIR R4](https://www.hl7.org/fhir/R4/): external interoperability standard.
  The generated resources have not been independently certified for conformance.
- [WHO ICD API](https://icd.who.int/icdapi): external terminology/API service,
  with its own registration, access and licence terms.
- [NAMASTE portal](https://namstp.ayush.gov.in/): external AYUSH terminology source.
  The small bundled dataset is labelled synthetic/dummy; the demo mappings are
  not independently verified official terminology equivalences.
- The SIH problem statement and `references/Proposed Terminology Translation
  Framework.pdf` are external supplied/reference material. Their exact
  authorship/version and redistribution permission are not established by this
  repository; no authorship or blanket relicensing is asserted.

## Software

[FastAPI](https://fastapi.tiangolo.com/), [Uvicorn](https://www.uvicorn.org/),
[pandas](https://pandas.pydata.org/), [Requests](https://requests.readthedocs.io/),
[python-dotenv](https://github.com/theskumar/python-dotenv),
[FuzzyWuzzy](https://github.com/seatgeek/fuzzywuzzy),
[python-Levenshtein](https://github.com/rapidfuzz/python-Levenshtein) and
[Chart.js](https://www.chartjs.org/) are external implementations. Fuzzy matching
scores are similarity heuristics, not clinical confidence probabilities.
FuzzyWuzzy/Levenshtein have their own copyleft terms; this project does not
relicense them. Preserve all upstream notices for installed/bundled versions.

No patient record, credential or reference PDF is copied into the public
portfolio summary. A dummy dataset is demonstration input, not proof of real
patient monitoring, real Ministry use or clinical validation.

## Explicit ownership and permission requests

The supplied framework PDF, SIH challenge statement, official terminologies and standards are **not claimed as original Sarthak-authored material**. Exact sources, terms and contact routes are in THIRD_PARTY_NOTICES.md and docs/PERMISSIONS.md. An application-code licence requires approval from the relevant team copyright holders; no permission is invented.
