# BariStore Community Modules

Build a store with account-protected downloads, connect a companion app or add a single Shortcut. Combine features as needed. An app listing is optional. A module is a single `.bsm` file. You can build one without maintaining a fork of BariStore.

**Requires [BariStore 1.6.0](https://github.com/barismd/BariStore) or later.**

[Build a module](GUIDE.md) · [Submit for review](https://github.com/barismd/BariStore-Modules/issues/new?template=module.yml)

## Find a module

Open **Options → Modules → Module repositories → Community Modules**. Select a module, read its permissions and confirm only if you trust the publisher. You can turn off one module or pause all of them without losing your choices.

See the [catalog](catalog.json) for the current list. Only modules approved by **@barismd** appear here. Opening an issue or passing an automated check does not publish anything.

## What can you build?

| Idea | What the user gets | How it works |
| --- | --- | --- |
| An installer or debugger companion | An Install with button | Accept an IPA link in your app after approval. Add a My Apps folder independently. |
| A provider account | Public listings with protected downloads | Sign users in on your site. BariStore checks approval over HTTPS after they return. |
| A signing preset | An option for selected apps | Request supported IPA resource, Info.plist and entitlement changes for review. BariStore handles signing. |
| A course library | A set of study apps and release notes | Offer apps in their existing categories, add news and group installed apps in My Apps. |
| A translation pack | A selectable language for navigation | Supply translated labels. BariStore retains control of permission and account prompts. |
| A studio release channel | A choice between standard and studio builds | Offer complete, authorized IPAs for your app with their hashes. Use your own sign-in site if needed. |
| A project preset | Settings that apply only to one app | Match the original bundle ID and propose resource changes for review. |

These are examples of what developers can build. See the [guide](GUIDE.md) for working code and limits.

## Submit a module

Publish your open-source code and a versioned HTTPS download. [Open a module review](https://github.com/barismd/BariStore-Modules/issues/new?template=module.yml) with the exact source revision, license, build steps, permissions, screenshots and test instructions. Never include passwords, keys, certificates, payment information, pairing files or private app downloads.

[Review and publication checklist](REVIEW.md) · [Report a catalog problem](https://github.com/barismd/BariStore-Modules/issues/new)
