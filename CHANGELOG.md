## 0.2.6 — 2027-01-02

- Stable release based on 0.2.6-RC1. Includes the tested addon behavior with updated version metadata and installation links.

## 0.2.5-RC1 - 2026-12-17

## 0.2.6-RC1 — 2026-12-26

- Repair audited Hungarian authoring text; preserve original English game names, technical tokens and user/native data.
- Verify actual locale routes in Lua 5.1 and LuaJIT; reject stale reviewed translations and invalid extraction bindings where a catalog is used.
- Native rendering and live raid/server acceptance remain separate.

- Adapt EC navigation and topic pages to ElvUI 7; retain setting owners and operational controls.
- Reviewed core: 2026.12.17-Mortoize-RC4; capability-based fallback. Native acceptance pending.

## 0.2.4-RC1

ElvUI7 cohort adapters and compatibility documentation. Ingame acceptance pending.

## 0.2.2-RC1 - 2026-12-14

Uses portable Achievement-link string syntax with unchanged Lua 5.1 values and module API. Required Lua 5.1/LuaJIT compiler and inline XML checks guard installer payloads. The user tested and accepted the compatibility fix on both WowClient64 and the original WoW 3.3.5a client on 2026-12-14; this does not assert new raid/server acceptance.

## 0.2.1 - 2026-12-09

Stable release of the latest maintained 0.2.0-RC13 candidate, with audited documentation and installer metadata. Original-WotLK APIs, storage ownership, protocols and optional capability contracts are preserved; addon release labels may differ. Required interoperability and product regressions are rerun for this release. Native server/raid/render acceptance is documented separately.

# 0.2.0-RC11 — 2026-12-08, local only

## 0.2.0-RC13 (local candidate)

Unified product display colors in configuration, runtime headings and addon labels; preserve original names, locales and profile fonts.

Validation: portable Lua 5.1 and product CI; native-client rendering remains separate.

## 0.2.0-RC12 — 2026-12-09 (local RC)

Hungarian terminology and help corrections; preserve English WoW terms and multilingual aliases. Bound addon-owned button captions without changing the profile font. Existing gameplay/data/protocol contracts remain unchanged. Offline checks and native-client acceptance are separate.

Guild notifications mark one fixed-deadline refresh dirty. Member readers and shared comm dispatch refresh before use. Containers immediately hides unvalidated suppliers while retaining valid online peer data privately; complete refresh republishes only current online members. Partial/error states stay pending with bounded retry. Member status distinguishes absent, offline and pending; detailed reads validate the returned name. Full scan callbacks and source events are recorded separately. Intermediate offline transitions without an intervening observation are batched; scoped bank-cache effects and system offline messages are preserved.

# 0.2.0-RC10 — 2026-12-08, local only

Guild notifications mark one fixed-deadline refresh dirty. Member readers and shared comm dispatch refresh before use. Containers immediately hides unvalidated suppliers while retaining valid online peer data privately; complete refresh republishes only current online members. Partial/error states stay pending with bounded retry. Member status distinguishes absent, offline and pending; detailed reads validate the returned name. Full scan callbacks and source events are recorded separately. Intermediate offline transitions without an intervening observation are batched; scoped bank-cache effects and system offline messages are preserved.

# 0.2.0-RC9 — 2026-12-08, local only

Guild notifications mark a bounded refresh dirty. Member readers and shared comm dispatch refresh before use. Containers invalidates guild bank cache on the first dirty transition, including interleaved comm refreshes. Full scan callbacks and source event counts are recorded separately.

# 0.2.0-RC8 — 2026-12-08, local only

Guild notifications mark a bounded refresh dirty. Member readers and shared comm dispatch refresh before use. Containers invalidates guild bank cache on the first dirty transition, including interleaved comm refreshes. Full scan callbacks and source event counts are recorded separately.

## 0.2.0-RC7 — 2026-12-08 (local, unpublished)

- Add an opt-in DataStore.guild-roster phase and bounded guildRosterReads trace field when MortoizeStabilityMonitor is recording.
- Record calls, native row reads and nil/false names in heartbeat buckets0..7, tagged2026.12.08.1. Guild names, member names and payloads are not retained.
- Preserve the existing synchronous roster scan, native API call count, offline transitions and error propagation. Capture replacement/stop prevents stale writes.
- Keep provider APIs, SavedVariables schemas, locale/help behavior and original WoW3.3.5a/build12340/Interface30300/Lua5.1 target.
- Offline and actual-installer checks are separate from the pending native startup/FPS/disconnect measurement. No GitHub publication.

## 0.2.0-RC6 - 2026-12-07 (local, unpublished)



Cold startup retains help chapter metadata; complete help bodies load on first read from an optional addon. All ten languages, saved choices, search and EC help remain supported. Message tables instantiate only on first access per locale. Keep all installer folders together.

## 0.2.0-RC3 — local locale display fix

## 0.2.0-RC5 — 2026-12-07

README and visual identity RC for original WoW 3.3.5a.

- Product-specific gold/blue logo and wordmark, with light/dark artwork and local PNG/SVG assets.
- Centered README header with live CI, prerelease version, client, language, issue and support badges.
- Short features and quick start, direct installer links, ten-language manual navigation and collapsible folder/developer details.
- Existing original screenshots, accepted emblems and upstream credits are retained. The complete logo assets accompany the installable documentation.

This is an RC prerelease. This revision changes documentation, artwork and release-version metadata; gameplay behavior, saved-data schemas and integration ownership are unchanged. Existing localization and searchable EC help are retained. No additional native-client acceptance or live installation is claimed.


## 0.2.0-RC4 — 2026-12-07

Documentation and localization RC for original WoW 3.3.5a.

- Ten selectable UI/help languages: enUS, deDE, frFR, esES, esMX, ruRU, koKR, zhCN, zhTW and huHU; enGB uses enUS. New installations follow the client language and manual choices persist.
- Complete Markdown manuals and chapter-based help inside the native ElvUI /ec tree, with a language selector and cross-chapter search.
- Language names follow the selected UI language and include stable locale codes. This avoids foreign-script-only labels in the selector.
- Addon identities remain unchanged in every language. Hungarian retains English WoW names and established game terminology.
- Buy Me a Coffee support link in the documentation and generated in-game guide: https://buymeacoffee.com/mortoize.
- Existing character/guild data, native client locale, user font settings and integration ownership are preserved. No new automatic financial action is introduced.

This remains an RC prerelease. Additional language catalogs contain machine translation and welcome native-speaker review. Asian-language content requires appropriate font coverage; readable language labels alone do not provide CJK/Hangul glyphs. Native renderer/combat/server acceptance is separate from offline CI. Close WoW, back up your own SavedVariables, install every addon folder from the ZIP, and restart the entire client. Do not copy someone else's WTF files.


Language names follow the selected UI language and include ASCII locale IDs. Addon names and colored version headers retain their original English identity in every locale. No font/profile, GetLocale, protocol or SavedVariables change.

## 0.2.0-RC2 — local documentation packaging

Bundle all public root Markdown referenced by the manual. Repository source/license links remain usable from the installer. Previous unpublished candidate archives are retained. Runtime behavior is unchanged.

# Changelog

## 0.2.0-RC1 — local, unpublished

- Added all original WotLK client locales plus Hungarian, automatic client matching and manual selection.
- Added complete multilingual Markdown guides and EC chapter/search readers.
- Kept native data, player text, original dependencies and English WoW terminology in Hungarian.
- Offline verification and local packages only; no GitHub publication or live deployment.

## 0.1.0-RC1 — 2026-12-06

First maintained WotLK fork release. Includes the existing Inventory/Stats unit filtering and batching, and the atomic incremental Achievement provider.

## Additional release context moved from the README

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

## 0.2.3-RC1 development candidate

Bounded immutable-link itemID cache; character inventory counts are recomputed from current public tables, no stale alt snapshots or SV mutation.

`python -X utf8 -B Development/test_luajit_runtime.py` checks actual runtime code against frozen previous behavior in real Lua5.1/LuaJIT, including optional module absence. `LUAJIT_KERNEL_ARCHIVE` selects actual installer bytes. Full publication CI remains required; no native WoW/FPS acceptance claimed.


## 0.2.3-RC2

Accepted first-pass Lua 5.1/LuaJIT behavior is unchanged. Refresh installer download links and accepted-state release metadata; previous immutable RC package is retained.
