# Team, standards and external resources

## Contribution boundaries

Git history records Sunny Thakur / `Sunnythakur10`, `MemoCode101`, Sarthak Prasad
Kulkarni and `copilot-swe-agent[bot]`. Handle aliases are not independently
merged into one identity. Sarthak's direct commits cover UI organization,
landing/conversion screens and integration; merge commits record review and
integration of AI-assisted search/UI/demo work. No sole authorship of the
whole platform, medical terminologies or standards is claimed.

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
