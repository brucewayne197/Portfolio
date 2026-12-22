# India technical openings

[View runs or start a scan](https://github.com/brucewayne197/Portfolio/actions/workflows/job-watch.yml)

The scheduled workflow polls public Greenhouse and Lever boards at 17 minutes past each UTC hour. GitHub can delay runs. Download the openings artifact from a successful run to see the boards that responded and candidate listings, with Hyderabad first. A missing board indicates a failed request. A match is a lead, not proof of eligibility. Boards and their identifiers can change.

Run locally from the repository root with Python 3.10 or later.

```sh
python3 -m unittest discover -s job-watch
python3 job-watch/scan.py > openings.json
```

To exclude previously reviewed jobs locally, pass the path to a private JSON array of job keys as the first argument. Each scheduled snapshot is complete so that a missed run does not lose leads. Compare keys across snapshots before applying.

This scanner has read-only repository access. It never submits forms. Application handling and cross-run history belong in a separate private process. Keep personal data, credentials, application history and résumés out of this repository and its artifacts.

For India, the nominal scheduled start is 47 minutes past each hour (IST). To start an immediate scan, open the workflow link above and choose **Run workflow** on the `main` branch. Changes under `job-watch/` on `main` also trigger a scan.
