# SOC case study: repeated SSH login failures

This is a **simulation**, not an incident report. The CSV contains invented events and documentation-only IP addresses. No traffic was sent and no production or home-lab logs were collected.

## Reproduce the alert offline

Run `python3 evidence/soc-lab/review_ssh_fixture.py` from the portfolio repository root. The script only reads the included CSV. It groups failed events by source and alerts once per burst when a source reaches five failures in a rolling five-minute window.

Expected: `09:04:40 UTC 192.0.2.10: 5 failures in the last 5 minutes`.

The later accepted login from the same source is a separate triage signal. An alert alone does not establish that the session was unauthorized.
