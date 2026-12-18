# Local notes app

The Archive screen reads its empty-state text from `app.txt`. Use
`python3 check.py` to check the Archive wording.

Upgrades retain the existing local archive. Each entry already has its original
`archived_at` timestamp, and some entries are older than 90 days. The export
includes every note still in the archive. Removed notes can no longer be exported
or recovered in the app.

There is no automatic expiry today. No decision has been recorded about the
first cleanup after an upgrade.
