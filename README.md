# Instagram Unfollowers Checker

Compare two username lists and find accounts you follow that do not follow you back.

## Important limitation

This project does **not** ask for your Instagram password, use cookies, or log in to Instagram. Instagram does not provide complete follower/following lists through its public profile pages or a supported unauthenticated API. As a result, this tool does not pretend it can reliably download those lists from a username alone.

Instead, provide two lists that you have lawfully obtained from publicly visible information:

- `data/following.txt`: accounts you follow
- `data/followers.txt`: accounts that follow you

Put one username per line. A leading `@` and Instagram profile URLs are accepted. Blank lines and comments beginning with `#` are ignored.

## Run locally

Requires Python 3.10+.

```bash
python -m pip install -r requirements.txt
python unfollowers.py --following data/following.txt --followers data/followers.txt --output unfollowers.csv
```

The CSV contains the usernames in your following list that are absent from your followers list.

## Run with GitHub Actions

1. Add your two lists to the repository at the paths above (or change the paths in the workflow inputs).
2. Open **Actions** → **Find Instagram non-followers** → **Run workflow**.
3. Enter your Instagram username (for report labeling) and the two file paths.
4. Download the `unfollowers-report` artifact from the completed run.

The workflow is manual only; it does not run on a schedule and does not contact Instagram.

## Privacy and safety

- Never add passwords, session cookies, access tokens, or private account data.
- The workflow uses read-only repository access and uploads only the generated CSV report.
- If the lists are incomplete or outdated, the report will be incomplete or outdated too.
- Respect Instagram's terms and other users' privacy when collecting public information.
