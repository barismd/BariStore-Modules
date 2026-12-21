# Catalog review

Anyone can submit an open-source module via the [issue form](https://github.com/barismd/BariStore-Modules/issues/new?template=module.yml). Only @barismd approves entries. Each new version needs a fresh review.

1. Check the license, actual use case, source revision and publisher. Look for overlapping modules and unnecessary permissions.
2. Rebuild the manifest and any program from the published source. Inspect the archive, compare its contents, verify the downloaded package’s SHA-256 and confirm the signing fingerprint through an independent channel. Never ask for a private key.
3. Check the domains, data flow, update URL and the rights to distribute any apps. Test cancellation, disabled modules, conflicts, updates and removal with test data.
4. Record the decision on the issue. After approval, add one entry to the modules array in [catalog.json](catalog.json) and run `python3 check.py`. Use a versioned URL that always serves the reviewed bytes.
5. Check the listing and permissions in BariStore. If the package changes unexpectedly, remove its entry and investigate. Removing a listing does not remove installed modules from devices.

Example entry with fictional values

```json
{
  "id": "org.example.notes",
  "name": "Notes",
  "url": "https://example.org/releases/1.0.0/Notes.bsm",
  "sha256": "0000000000000000000000000000000000000000000000000000000000000000"
}
```

The automated check validates catalog metadata and the local tutorial. It does not fetch submitted packages, audit code, grant approval or publish entries. A catalog hash pins one download. Also inspect the module’s own update behavior before approval.
