# Make your first module

Start with [Labels](examples/labels/module.json). It contains one picker. No compiler or server is needed.

## 1. Edit

Save the JSON as **module.json**. Give it your own ID, name and author. Change the two labels and their matching rename values. Use a new ID for a different module and a higher version for an update.

To show the picker only for one app, add this property just after the opening brace. Replace the example ID with the app’s original bundle ID.

```text
"targets": ["org.example.notes"],
```

If your module supplies its own direct app listings, add `"ownAppsOnly": true` to exclude local files and other catalogs, including those offering the same app. A later change to the installation ID does not affect this match.

## 2. Pack

Compress **module.json** by itself and rename the ZIP to **MyLabels.bsm**. Open the ZIP to check that the file is at the root.

To reproduce the included unsigned example from this repository, run the following from the repository root. This rebuilds the sample file and prints its SHA-256.

```sh
python3 examples/labels/build.py
```

## 3. Check

Import from Files, review the permissions and try both choices. Cancel at the review sheet. Also check an unrelated app, a changed bundle ID and the global Modules switch. Disable any other processor that wants to rename the same app.

## Go further

| To add | Use |
| --- | --- |
| Apps, sources or news | [Collection example](https://github.com/barismd/BariStore/blob/test/docs/modules/examples/collection.json) |
| A language | [Translation example](https://github.com/barismd/BariStore/blob/test/docs/modules/examples/italiano.json) |
| Commands, preferences or computed changes | [WebAssembly walkthrough](https://github.com/barismd/BariStore/blob/test/docs/modules/runtime.md) |
| Private downloads | [Provider protocol](https://github.com/barismd/BariStore/blob/test/docs/modules/reference.md#offer-a-private-download-alpha4) |
| Signing, publishing and updates | [Package reference](https://github.com/barismd/BariStore/blob/test/docs/modules/reference.md#sign-update-and-publish) |

Programs run in a limited worker. They can propose supported changes and choose authorized builds. They cannot read Apple ID sessions, signing keys or arbitrary local files. BariStore checks the proposed changes before signing. Review any request to send sensitive files to another app separately.

Unsigned modules require manual updates. For catalog review, publish a signed package and share only the public signing fingerprint. See [review steps](REVIEW.md).
