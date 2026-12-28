# Maintenance

## Launcher list

After publishing a game release, add its version at the start of that mod’s `versions` list in [docs/mods.json](docs/mods.json). Use the release’s publication date and exact asset URLs. Keep older stable entries while their downloads remain available, then update `lastUpdated`.

Keep `sourceName` and the three mod IDs unchanged. The launcher uses them to identify installed mods. Keep platform support consistent with the [install guide](README.md#install).

The **Check launcher source** workflow validates the JSON against the [official launcher schema](https://github.com/open-goal/launcher/blob/9e4fc050d98ed452e7e340b62c981e3df00699c0/schemas/mod-source/v1/mod-source-schema.v1.json).

Each game repository holds its own installer builds and releases.

## OpenGOAL updates

The **Check OpenGOAL updates** workflow checks stable releases of the tooling and Launcher daily on GitHub and when the compatibility list changes. Run it manually from Actions for an immediate check. Each new version that needs review gets one issue assigned to the hub owner.

Record the results in the issue before changing support. Use [the compatibility settings](docs/compatibility.json) for both release series. A patch approval covers only that exact tag.

- For **Launcher**, add the verified tag to `launcher.patches`. For a new release series, set `launcher.baseline` to the verified tag and clear the previous patches.
- For **tooling**, add verified patches to the list used by the installers. When all three games ship a new baseline, update `tooling.index` and check `tooling.files` against the new packages. Keep older lists available to existing installations.

### Compatible tooling patches

The v0.4.3 installers also support v0.4.2 offline. For later stable v0.4.x patches, first verify all official archive digests and compare their contents with v0.4.3. Review the upstream source changes. The executable and library names must be unchanged. All packaged game data outside `goal_src/jakx/` must be byte-identical. Check native compilation, graphics fingerprints and all three conversions. Keep the existing disc and runtime integrity checks.

After review, add one entry keyed by the exact tag in the `profiles` object of [the compatibility list](docs/tooling/0.4.3.json). Use the same structure as [previous-tools.json](https://github.com/JacopoBassan/the-cinematic-legacy-jak3/blob/main/builder/previous-tools.json). Include the complete `goal_src` file count and tree digest plus six file digests for each platform. Use the builder's tree hash over sorted relative paths. Keep the list below 64 KiB. Never include a URL, script, path override or game data in an entry.

The installers independently check the trilogy source tree, game data and binaries. A compatible patch only needs this single hub update. Changes to the trilogy, library layout, fingerprints or required installer behavior need a new installer review.

## Comparison images

When a release changes how a model looks, capture the affected comparisons again from that build before publishing. Use the same view in the original game and the mod. Update the gallery, its image manifest, and any docs or launcher artwork that show the old model as current.

[Back to the main page](README.md)
