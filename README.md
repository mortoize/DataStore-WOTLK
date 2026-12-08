## Local 0.2.0-RC11 — guild performance (unpublished)

Guild notifications mark one fixed-deadline refresh dirty. Member readers and shared comm dispatch refresh before use. Containers immediately hides unvalidated suppliers while retaining valid online peer data privately; complete refresh republishes only current online members. Partial/error states stay pending with bounded retry. Member status distinguishes absent, offline and pending; detailed reads validate the returned name. Full scan callbacks and source events are recorded separately. Intermediate offline transitions without an intervening observation are batched; scoped bank-cache effects and system offline messages are preserved. Native startup/FPS/disconnect acceptance remains separate.

## Local 0.2.0-RC10 — guild performance (unpublished)

Guild notifications mark one fixed-deadline refresh dirty. Member readers and shared comm dispatch refresh before use. Containers immediately hides unvalidated suppliers while retaining valid online peer data privately; complete refresh republishes only current online members. Partial/error states stay pending with bounded retry. Member status distinguishes absent, offline and pending; detailed reads validate the returned name. Full scan callbacks and source events are recorded separately. Intermediate offline transitions without an intervening observation are batched; scoped bank-cache effects and system offline messages are preserved. Native startup/FPS/disconnect acceptance remains separate.

## Local 0.2.0-RC9 — guild performance (unpublished)

Guild notifications mark a bounded refresh dirty. Member readers and shared comm dispatch refresh before use. Containers invalidates guild bank cache on the first dirty transition, including interleaved comm refreshes. Full scan callbacks and source event counts are recorded separately. Native startup/FPS/disconnect acceptance remains separate.

## Local 0.2.0-RC8 — guild performance (unpublished)

Guild notifications mark a bounded refresh dirty. Member readers and shared comm dispatch refresh before use. Containers invalidates guild bank cache on the first dirty transition, including interleaved comm refreshes. Full scan callbacks and source event counts are recorded separately. Native startup/FPS/disconnect acceptance remains separate.

## Local 0.2.0-RC7 guild diagnostics — 2026-12-08 (unpublished)

When MortoizeStabilityMonitor is recording, the first eight heartbeat buckets include completed guild callback counts, native roster-row read counts and missing-name counts. Recording retains numbers only. The existing roster scan and offline transitions remain active. This candidate measures the remaining startup stall; native performance acceptance is pending. Keep all installer folders together and retain existing WTF/SavedVariables. Published download links below refer to the public RC5 release.

<div align="center">

# DataStore

[![CI](https://github.com/mortoize/DataStore-WOTLK/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mortoize/DataStore-WOTLK/actions/workflows/ci.yml) [![RC release](https://img.shields.io/github/v/release/mortoize/DataStore-WOTLK?include_prereleases&sort=semver&label=release&style=flat)](https://github.com/mortoize/DataStore-WOTLK/releases) [![Original WoW 3.3.5a](https://img.shields.io/badge/WoW-3.3.5a-d7b56d?style=flat)](#install-and-update) [![Ten languages](https://img.shields.io/badge/languages-10-76b8e7?style=flat)](#documentation-and-languages)

[![GitHub issues](https://img.shields.io/github/issues/mortoize/DataStore-WOTLK?style=flat)](https://github.com/mortoize/DataStore-WOTLK/issues) [![Buy Me a Coffee](https://img.shields.io/badge/Buy_Me_a_Coffee-support-ffdd00?style=flat&logo=buymeacoffee&logoColor=000)](https://buymeacoffee.com/mortoize)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/branding/logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/branding/logo-light.png">
  <img src="docs/branding/logo-light.png" alt="DataStore logo" width="720">
</picture>

**Provide observed own-character data to compatible WotLK addons through a modular provider bundle.**

[Download RC](https://github.com/mortoize/DataStore-WOTLK/releases/download/v0.2.0-RC5/DataStore-WOTLK-0.2.0-RC5.zip) · [Documentation](docs/README.md) · [Report an issue](https://github.com/mortoize/DataStore-WOTLK/issues) · [Support development](https://buymeacoffee.com/mortoize)

[Features](#features) · [Quick start](#quick-start) · [Install](#install-and-update) · [Languages](#documentation-and-languages) · [Help](#help-and-support)

</div>

## Features

- Bundle DataStore and fifteen original-WotLK provider modules.
- Expose observed equipment, inventory, talents, Quests and character information.
- Keep bank, mailbox, auction and profession observations tied to real visits.
- Provide cached cross-character data to compatible consumer addons.
- Preserve upstream method names, character keys and component credits.

## Quick start

1. Install DataStore and all provider folders required by your consumer addon.
2. Log in on each character; visit the bank, mailbox or profession window where needed.
3. Open the consumer addon and check provider availability and timestamps.

## Install and update

**Original World of Warcraft 3.3.5a · build 12340 · Interface 30300 · Lua 5.1.**

<!-- installer-download:start -->
**Download the installable ZIP:** [DataStore-WOTLK-0.2.0-RC5.zip](https://github.com/mortoize/DataStore-WOTLK/releases/download/v0.2.0-RC5/DataStore-WOTLK-0.2.0-RC5.zip)

Current version: **0.2.0-RC5** — RC prerelease. [Release notes and SHA256 checksums](https://github.com/mortoize/DataStore-WOTLK/releases/tag/v0.2.0-RC5). Use this installer; GitHub's automatic **Source code (zip)** archive is the development checkout.
<!-- installer-download:end -->

Close WoW completely, extract every addon folder from the ZIP directly into `Interface/AddOns`, enable the addon and its dependencies, then restart the entire client. Keep your own WTF/SavedVariables when updating.

No separate mandatory addon dependency. ElvUI is optional for the integrated help reader.

<details>
<summary>Included addon folders</summary>

- `DataStore`
- `DataStore_Achievements`
- `DataStore_Auctions`
- `DataStore_Characters`
- `DataStore_Containers`
- `DataStore_Crafts`
- `DataStore_Currencies`
- `DataStore_Inventory`
- `DataStore_Mails`
- `DataStore_Pets`
- `DataStore_Quests`
- `DataStore_Reputations`
- `DataStore_Skills`
- `DataStore_Spells`
- `DataStore_Stats`
- `DataStore_Talents`

</details>

## Documentation and languages

[English](docs/enUS/README.md) · [Magyar](docs/huHU/README.md) · [Deutsch](docs/deDE/README.md) · [Français](docs/frFR/README.md) · [Español (España)](docs/esES/README.md) · [Español (Latinoamérica)](docs/esMX/README.md) · [Русский](docs/ruRU/README.md) · [한국어](docs/koKR/README.md) · [简体中文](docs/zhCN/README.md) · [繁體中文](docs/zhTW/README.md)

Read the [complete manual index](docs/README.md) for settings, examples and troubleshooting. Fresh installations follow the original client language; enGB uses enUS. A manual selection is saved. Hungarian keeps English WoW names and terminology. Additional language catalogs include machine translation; native-speaker review is welcome. CJK/Hangul content requires suitable in-game font coverage.

Open `/ec` → this addon → **Help** for the menu-based guide, language selector and search. Without ElvUI, the Markdown manual remains available; ElvUI is not required for the addon's main function.

## Integrations

A maintained original-WotLK fork of DataStore, not a standalone character dashboard. Compatible consumers include the documented Mortoize personal-character views. ElvUI is optional for the shared help reader.

## Help and support

[Report a reproducible issue](https://github.com/mortoize/DataStore-WOTLK/issues) with the addon version, steps and a focused Lua error. See [SUPPORT.md](SUPPORT.md) and [CONTRIBUTING.md](CONTRIBUTING.md) for reporting and translation contributions.

If the addons help you, [Buy Me a Coffee](https://buymeacoffee.com/mortoize) supports their development. Donations are optional.

<details>
<summary>For developers: source layout and validation</summary>

Runtime sources are in `Source/`; portable test/build helpers are in `Development/`. See [TESTING.md](TESTING.md), [CHANGELOG.md](CHANGELOG.md) and [the visual identity assets](docs/branding/README.md).

CI checks original Lua 5.1, the explicit TOC/XML/asset manifest and selected behavioral regressions. Its badge shows workflow status; native rendering, combat/taint and server/raid acceptance are separate checks.

</details>

## Credits and licenses

DataStore is an upstream-origin provider project maintained here as a WotLK fork. Its original authors and component notices are retained. Original Mortoize code, publication tooling and new artwork use MIT. Inherited code, data, fonts, media and bundled libraries retain their own terms. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

### Local performance RC 0.2.0-RC6

This local candidate is not published to GitHub. Install every folder from the installer ZIP, including the optional `DataStore-WOTLK_Documentation` folder. Help content loads on first reading; chapter names remain available in the ElvUI tree. All ten languages and saved choices are preserved. Keep existing WTF/SavedVariables. A full client restart discovers the added data folders. Offline checks do not replace native client acceptance.


### Guild read freshness in the local performance candidate

`DataStore:IsGuildRosterReady()` refreshes pending work and reports whether a complete, current snapshot is available. `DataStore:GetGuildMemberStatus(name)` returns `member, online, fresh`; a pending snapshot returns `nil, nil, false`. Membership and online status are different values. `DataStore:GetGuildMemberInfo(name)` reads one native detail row from the shared index and verifies the returned name; it returns nil while data is pending or the index changed.

The supplier map from `GetGuildBankTabSuppliers()` is a stable read-only validated view. Roster notifications hide unvalidated suppliers immediately; the private observations of still-online peers survive unrelated guild changes. A complete refresh republishes valid suppliers without a new network request. Confirmed offline, disable and guild-scope changes remove affected state. Bank/member readers and the central comm path refresh before using indexes. Native failures and incomplete rosters retry with a bounded delay; they do not grant fresh status.

Repeated intermediate roster notifications are batched. The old per-notification count of unobserved intermediate offline transitions is not promised; observed transitions and system offline messages retain their notifications, and the scoped bank-cache effects are tested across interleaved comm writes. DataStore drafts RC8 and RC9 were superseded during offline review and never installed.


Local cold metadata guard: an incomplete pass stops at the first missing name and retries after the existing bounded delay. Partial indexes do not become ready. Probe revision2026.12.08.3 records actual attempted row reads, including an early-stopped pass; the reported guild size is not substituted for attempted work. This follows the observed RC10 first pass with559missing names and does not restore the rejected RaidHelper RC9.
