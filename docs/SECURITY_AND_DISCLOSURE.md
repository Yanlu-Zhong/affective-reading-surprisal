# Security and disclosure notes

Before making changes public, confirm that the repository contains no:

- manuscript or submission identifiers;
- reviewer correspondence;
- participant identifiers or demographic fields;
- local filesystem paths, usernames, or credentials;
- proprietary API keys or model-access tokens;
- restricted lexicon source files;
- copyrighted corpus text beyond clearly licensed excerpts;
- exact empirical outputs that reveal anonymous findings.

The script `scripts/check_public_release.py` scans for common disclosure markers and private-path patterns. Automated scanning is supportive, not a substitute for manual review.
