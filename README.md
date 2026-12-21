# BariStore Community Modules

Add an installation option, publish a collection of apps or translate BariStore. A module is a single `.bsm` file. You can build one without maintaining a fork of BariStore.

**Available in [BariStore 1.6.0-alpha.4](https://github.com/barismd/BariStore/tree/test).** The stable 1.5 release does not include modules.

[Try the example](#try-labels) · [Build a module](GUIDE.md) · [Submit for review](https://github.com/barismd/BariStore-Modules/issues/new?template=module.yml)

## Find a module

Open **Options → Modules → Module repositories → Community Modules**. Select a module, read its permissions and confirm only if you trust the publisher. You can turn off one module or pause all of them without losing your choices.

The [catalog](catalog.json) starts empty. Only modules approved by **@barismd** appear here. Opening an issue or passing an automated check does not publish anything.

## Try Labels

[Download Labels.bsm](https://raw.githubusercontent.com/barismd/BariStore-Modules/main/examples/labels/Labels.bsm) · [Read its complete source](examples/labels/module.json)

This **unsigned tutorial** is separate from the reviewed catalog. It requests permission to change an app’s display name. It has no network endpoints, account access or executable code.

1. Save the file to Files. In BariStore open **Options → Modules → Add module → From Files**.
2. Select **Labels.bsm** and review the unsigned package warning.
3. Open an app. Under **Advanced → Labels → Display name** choose **Work Notes** or **Field Notes**.
4. Tap **Install**, choose a signer if asked and check the proposed change. Tap **Cancel** to try it without installing anything.

The picker starts off and works on any app. The name changes only for the installation you approve. Your bundle ID stays the same. To remove the example, open **Options → Modules → Labels → Remove module**.

## What else could you build?

| Idea | What the user gets | How it works |
| --- | --- | --- |
| A course library | A set of study apps and release notes | Offer apps in their existing categories, add news and group installed apps in My Apps. |
| A translation pack | A selectable language for navigation | Supply translated labels. BariStore retains control of permission and account prompts. |
| A studio release channel | A choice between standard and studio builds | Offer complete, authorized IPAs for your app with their hashes. Use your own sign-in site if needed. |
| A project preset | Settings that apply only to one app | Match the original bundle ID and propose resource changes for review. |

These are examples of what developers can build. See the [guide](GUIDE.md) for working code and limits.

## Submit a module

Publish your open-source code and a versioned HTTPS download. [Open a module review](https://github.com/barismd/BariStore-Modules/issues/new?template=module.yml) with the exact source revision, license, build steps, permissions, screenshots and test instructions. Never include passwords, keys, certificates, payment information, pairing files or private app downloads.

[Review and publication checklist](REVIEW.md) · [Report a catalog problem](https://github.com/barismd/BariStore-Modules/issues/new)
