# Build a BariStore module

1. Follow the [quick start](https://github.com/barismd/BariStore/blob/main/docs/modules/README.md) to create `module.json`. Choose a unique module ID and increment the version for each update.
2. Put `module.json` at the root of a ZIP archive and rename it with the `.bsm` extension. Use the signing tool linked below for publication.
3. Import your package from Files. Review its permissions, test cancellation and check that disabling the module removes its options.
4. Use `targets` to limit controls to original bundle IDs. Use `ownAppsOnly` for apps your module offers directly. Test custom bundle IDs and conflicts with other modules.

## Go further

| To add | Use |
| --- | --- |
| Apps, sources or news | [Collection example](https://github.com/barismd/BariStore/blob/main/docs/modules/examples/collection.json) |
| A language | [Translation example](https://github.com/barismd/BariStore/blob/main/docs/modules/examples/italiano.json) |
| Commands, preferences or computed changes | [WebAssembly walkthrough](https://github.com/barismd/BariStore/blob/main/docs/modules/runtime.md) |
| Private downloads | [Provider protocol](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#offer-a-private-download) |
| Signing, publishing and updates | [Package reference](https://github.com/barismd/BariStore/blob/main/docs/modules/reference.md#sign-update-and-publish) |

Programs run in a limited worker. They can propose supported changes and choose authorized builds. They cannot read Apple ID sessions, signing keys or arbitrary local files. BariStore checks the proposed changes before signing. Review any request to send sensitive files to another app separately.

Unsigned modules require manual updates. For catalog review, publish a signed package and share only the public signing fingerprint. See [review steps](REVIEW.md).
