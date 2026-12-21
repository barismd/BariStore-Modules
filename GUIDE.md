# Build a BariStore module

1. Follow the [quick start](https://github.com/barismd/BariStore/blob/main/docs/modules/README.md) to create `module.json`. Choose a unique module ID and increment the version for each update.
2. Put `module.json` at the root of a ZIP archive and rename it with the `.bsm` extension. Use the signing tool linked below for publication.
3. Import your package from Files. Review its permissions, test cancellation and check that disabling the module removes its options.
4. Use `targets` to limit controls to original bundle IDs. Use `ownAppsOnly` for apps your module offers directly. Test custom bundle IDs and conflicts with other modules.

## Choose features

Mix these in one manifest. A fixed option needs only JSON. Use a WebAssembly program when a choice depends on the app or on user preferences.

| To add | Use |
| --- | --- |
| Install to or Install with | [Send an IPA link to a companion app](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#add-a-destination) |
| A My Apps folder | [Group apps by original bundle ID](https://github.com/barismd/BariStore/blob/main/docs/modules/examples/collection.json) |
| Pairing or certificate setup | [Ask for a separate transfer](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#exchange-data-with-a-cooperating-app). No processor is required. |
| IPA edits and entitlement requests | [Supported changes before signing](https://github.com/barismd/BariStore/blob/main/docs/modules/runtime.md#what-an-installation-can-request) |
| Your own prebuilt IPA variants | [Supply a processed IPA](https://github.com/barismd/BariStore/blob/main/docs/modules/runtime.md#supply-a-processed-ipa) |
| Apps, sources or news | [Collection example](https://github.com/barismd/BariStore/blob/main/docs/modules/examples/collection.json) |
| A language | [Translation example](https://github.com/barismd/BariStore/blob/main/docs/modules/examples/italiano.json) |
| Commands, preferences or computed changes | [WebAssembly walkthrough](https://github.com/barismd/BariStore/blob/main/docs/modules/runtime.md) |
| Private downloads | [Provider protocol](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#offer-a-private-download) |
| Signing, publishing and updates | [Package reference](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#sign-update-and-publish) |

For a store, listings stay public. Your website can link back to BariStore after sign-in. BariStore verifies the download over HTTPS. For a debugger companion, the receiving app handles debugging after the handoff.

Programs run in a limited worker. They can propose supported changes and choose authorized builds. They cannot read Apple ID sessions, signing keys or arbitrary local files. BariStore checks the proposed changes before signing. Review any request to send sensitive files to another app separately.

Unsigned modules require manual updates. For catalog review, publish a signed package and share only the public signing fingerprint. See [review steps](REVIEW.md).
