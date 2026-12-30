![The Cinematic Legacy. Original Jak and Daxter models on the left, cinematic models on the right across all three games.](artwork/banner.jpg)

Play the Jak and Daxter trilogy with Naughty Dog’s cinematic character models during normal gameplay.

[Jak and Daxter](https://github.com/JacopoBassan/the-cinematic-legacy-jak1) · [Jak II](https://github.com/JacopoBassan/the-cinematic-legacy-jak2) · [Jak 3](https://github.com/JacopoBassan/the-cinematic-legacy-jak3) · [Install](#install)

[![Installer downloads across all three games](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FJacopoBassan%2Fthe-cinematic-legacy%2Fdownload-stats%2Fbadge.json)](#install)

<table width="100%">
<thead><tr><th width="33%">Jak and Daxter</th><th width="33%">Jak II</th><th width="33%">Jak 3</th></tr></thead>
<tbody><tr>
<td><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak1/blob/main/docs/comparisons/jak1.md"><img src="artwork/jak1-comparison.jpg" alt="Jak and Daxter: original left, cinematic right" width="300"></a></td>
<td><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak2/blob/main/docs/comparisons/jak2.md"><img src="artwork/jak2-comparison.jpg" alt="Jak II: original left, cinematic right" width="300"></a></td>
<td><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak3/blob/main/docs/comparisons/jak3.md"><img src="artwork/jak3-comparison.jpg" alt="Jak 3: original left, cinematic right" width="300"></a></td>
</tr></tbody>
</table>

[Behind the scenes](docs/behind-the-scenes.md)

## Install

Use official OpenGOAL **v0.4.3** or **v0.4.2**. If you’re upgrading from older tooling, select v0.4.3 in **Settings > Versions** and rebuild each vanilla game before updating the mod. For Jak 1, install vanilla Jak II in the same launcher first.

1. Install the vanilla game in [OpenGOAL Launcher](https://opengoal.dev), then close the game.
2. Open **Settings > Mods**, paste this source URL, and press **Add**:

   ```text
   https://raw.githubusercontent.com/JacopoBassan/the-cinematic-legacy/main/docs/mods.json
   ```

3. Return to the game and open **Features > Mods**. Select **The Cinematic Legacy** for that game.
4. Press **Install**, wait for setup, then press **Play**.

The installer builds the replacements from your installed game files. No game models or textures are included. Python is included.

### Compatibility

The installers include both tooling profiles for offline use. For newer v0.4.x patches they can check a [reviewed list of file hashes](docs/tooling/0.4.3.json) over HTTPS. This check sends no game files or local paths. If a patch hasn't been approved, use one of the two bundled versions.

<table>
<thead><tr><th scope="col">Game</th><th scope="col">PAL disc</th><th scope="col">USA disc</th><th scope="col">Refreshed HUD</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak1/blob/main/docs/installation.md">Jak 1</a></th><td><code>SCES-50361</code></td><td><code>SCUS-97124</code> · Black Label and Greatest Hits</td><td>1.0</td></tr>
<tr><th scope="row"><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak2/blob/main/docs/installation.md">Jak II</a></th><td><code>SCES-51608</code></td><td><code>SCUS-97265</code> · v2.01 tested</td><td>1.2</td></tr>
<tr><th scope="row"><a href="https://github.com/JacopoBassan/the-cinematic-legacy-jak3/blob/main/docs/installation.md">Jak 3</a></th><td><code>SCES-52460</code></td><td><code>SCUS-97330</code></td><td>1.1</td></tr>
</tbody>
</table>

**Using Refreshed HUD?** Enable the pack under **Features > Texture Packs** and click **Apply Texture Changes** before installing the mod. Run mod setup again if you change the pack.

<table>
<thead><tr><th scope="col">Platform</th><th scope="col">Launcher install</th><th scope="col">Gameplay checks</th></tr></thead>
<tbody>
<tr><th scope="row">Windows x64</th><td>✅ Tested</td><td>✅ Tested</td></tr>
<tr><th scope="row">macOS · Apple Silicon</th><td>✅ Tested</td><td>✅ Tested</td></tr>
<tr><th scope="row">Linux x64 (e.g. Ubuntu and SteamOS)</th><td>✅ Tested</td><td>✅ Tested</td></tr>
</tbody>
</table>

Gameplay checks cover selected scenes and animations. The v0.4.2 update was tested in game on Windows with PAL discs. The macOS and Linux gameplay checks used earlier tooling.

**Saves:** Vanilla OpenGOAL saves are not imported automatically. You can copy your existing progress into the mod’s save folder and keep the original. [How to copy your saves](docs/copy-saves.md).

If you used **Add from File** before, keep that install until you have copied its saves to the source install. [Save copy guide](docs/copy-saves.md#from-an-earlier-local-install).

Manual downloads and game requirements: [Jak and Daxter](https://github.com/JacopoBassan/the-cinematic-legacy-jak1#install) · [Jak II](https://github.com/JacopoBassan/the-cinematic-legacy-jak2#install) · [Jak 3](https://github.com/JacopoBassan/the-cinematic-legacy-jak3#install).

## Why I made this

Jak and Daxter is probably my favorite trilogy of all time, and I spent countless hours playing these games when they first came out on PS2. I was already replaying them through PCSX2 when I found out about OpenGOAL, so you can imagine how happy I was.

Seeing the games in widescreen and at higher resolutions got me wondering what they would look like with the more detailed cutscene models during normal gameplay. I first asked about this on the OpenGOAL Discord [on 2 August 2024](https://discord.com/channels/756287461377703987/949828064026714174/1268810551509909575), and the replies explained why it wouldn’t be a simple swap: different skeletons, missing eye and facial animation, and a model importer that couldn’t bring over the facial blend shapes.

Two years later, I finally decided to have a go at making it work myself, and there turned out to be quite a bit more to it than swapping the models. I had to adapt them to the gameplay skeletons, fit their facial shapes to the games’ existing expression controls and rebuild the model data needed to make those deformations work. Eyes, jaw and brow movement, hands and clothing needed their own attention too.

For some characters, I combined cinematic models with gameplay parts or textures where I felt it better preserved their in-game appearance.

It took quite a bit of work, but here we are! These are Naughty Dog’s original models from the games, adapted for gameplay, and I hope you enjoy them as much as I do.

For Jak 1, the more detailed models come from Jak II, including Jak’s classic appearance from its opening cutscene.

I’ve put a lot of care into checking these models, though full playthroughs still need testing. If I’ve missed anything, just let me know and I’ll get it fixed! I might already be working on a few little touch-ups here and there.

[A look behind the scenes](docs/behind-the-scenes.md)

### From the community

> This is answering a childhood question I had as a kid.
>
> "Why don't Jak and Daxter look the same in cutscenes whilst I play?!"
>
> [u/RecklessRoller on Reddit](https://www.reddit.com/r/jakanddaxter/comments/1xzmrdj/comment/19su1vtx7yzxe/)

> The best gift I could ask for the 25th anniversary. Thanks Jacopo, much love if you read this!
>
> [Sinaa on X](https://x.com/Sinaa90s/status/2123136010926313968)

> Tbh im more excited of this mod than GTA VI, lol.
>
> [Sebastian on X](https://x.com/SebastianA27742/status/2123180699314245809)

> childhood fucking complete
>
> [u/pcheartless on Reddit](https://www.reddit.com/r/jakanddaxter/comments/1xzmrdj/comment/19su98s8psorl/)

## Models and forms

✅ Included in the mod.

<table>
<thead><tr><th scope="col">Model / form</th><th scope="col">Jak 1</th><th scope="col">Jak II</th><th scope="col">Jak 3</th></tr></thead>
<tbody>
<tr><th scope="row">Jak</th><td>✅</td><td>✅</td><td>✅</td></tr>
<tr><th scope="row">Daxter</th><td>✅</td><td>✅</td><td>✅</td></tr>
<tr><th scope="row">Dark Jak</th><td>-</td><td>✅</td><td>✅</td></tr>
<tr><th scope="row">Light Jak</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Samos</th><td>✅</td><td>✅¹</td><td>-</td></tr>
<tr><th scope="row">Keira</th><td>✅</td><td>✅¹</td><td>-</td></tr>
<tr><th scope="row">Sig</th><td>-</td><td>✅</td><td>✅²</td></tr>
<tr><th scope="row">Ashelin</th><td>-</td><td>✅</td><td>✅</td></tr>
<tr><th scope="row">Damas (rider)</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Kleiver (rider)</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Jinx</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Crimson Guard</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Cyber Errol</th><td>-</td><td>-</td><td>✅</td></tr>
<tr><th scope="row">Air transport</th><td>-</td><td>-</td><td>✅</td></tr>
</tbody>
</table>

¹ Jak II: stadium Samos and Keira. Their other scenes already use cinematic models. ² Jak 3: Sig’s rider and convoy models.

## Development

Each game repository contains its own builder and release workflow. This hub holds the launcher list and shared guides. [Maintainer guide](CONTRIBUTING.md).

Made possible by [OpenGOAL](https://opengoal.dev) and based on [OG-Mod-Base](https://github.com/OpenGOAL-Mods/OG-Mod-Base). All character models are Naughty Dog’s original work. Source code and license notices are in the game repositories.

Developed by [@jacopobassan](https://jacopobassan.me)

<sub>Crafted with help from Codex</sub>
