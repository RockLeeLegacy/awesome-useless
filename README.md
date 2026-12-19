# Awesome Useless

**A field guide to software solving problems nobody has.**

[Try the demo](#the-committee-of-thirteen) · [Browse 50 projects](#the-collection) · [Connect an agent](#use-with-an-agent) · [Help review a project](CONTRIBUTING.md)

A steam train runs through your terminal when you mistype a command. A distributed network counts its own members. Somewhere, a library refuses to even.

| If you have… | Take a look at… |
| --- | --- |
| 10 seconds | [sl](https://github.com/mtoyoda/sl) turns a typo into a train ride. |
| A spare afternoon | [Quine Relay](https://github.com/mame/quine-relay) takes the scenic route through 128 languages to print itself. |
| A distributed systems budget | [Hypermind](https://github.com/lklynet/hypermind) knows how many copies of Hypermind are running. |

## The Committee of Thirteen

Three departments must approve an integer before absolutely nothing happens. Run the preview with Python 3.10+ and Git. No packages, API keys or network access needed after cloning.

```sh
git clone https://github.com/RockLeeLegacy/awesome-useless.git
cd awesome-useless
python3 useless.py ceremony 13
```

```text
Is 13 thirteen? Yes.
Odd. Approved.
Work completed: 0. No changes were made.
```

Try **14** to meet the opposition. Run `python3 useless.py browse` for a surprise or `python3 useless.py browse coffee` to search by name, category or description.

The offline engine borrows ideas from [is-thirteen](https://github.com/jezen/is-thirteen), [cannot-even](https://github.com/blakek/cannot-even) and [nocode](https://github.com/kelseyhightower/nocode). All three routines are original. This demo cast is provisional while the [final ranking](data/audit.md) awaits evidence.

## Use with an agent

Start the local MCP server with `python3 useless.py mcp`. It waits for newline-delimited JSON-RPC on standard input. For clients using an `mcpServers` configuration, replace the example path with the absolute path to your checkout.

```json
{
  "mcpServers": {
    "awesome-useless": {
      "command": "python3",
      "args": ["/absolute/path/to/awesome-useless/useless.py", "mcp"]
    }
  }
}
```

Ask **“Run the ceremony for 14, then find a project about coffee.”** The server implements the 2025-06-18 tools subset over stdio. It exposes `ceremony`, `is_thirteen`, `even_review`, `do_nothing` and `browse`. See the [agent skill](skills/awesome-useless/SKILL.md) for examples and the CLI fallback.

## The collection

[Absolutely Nothing](#absolutely-nothing) · [Useless Libraries](#useless-libraries) · [Command Line Tools](#command-line-tools) · [Overengineered Solutions](#overengineered-solutions) · [Programming Languages](#programming-languages) · [Useless Websites](#useless-websites) · [Games Nobody Asked For](#games-nobody-asked-for) · [Pointless APIs](#pointless-apis) · [Artificial Unintelligence](#artificial-unintelligence) · [Browser Extensions](#browser-extensions)

These are research candidates. Some are archived, unlicensed or experimental. Follow the links to read about them. Inclusion is no recommendation to install anything.

[Source snapshots](data/review.md) · [Research ledger](data/research.md) · [JSON dataset](data/projects.json)

### Absolutely Nothing

- [kelseyhightower/nocode](https://github.com/kelseyhightower/nocode) — Empty software examples.
- [cbondurant/sudont](https://github.com/cbondurant/sudont) — Requests elevated permissions but does not execute the requested command.
- [madrobby/vapor.js](https://github.com/madrobby/vapor.js) — JavaScript framework containing zero lines of code.
- [cobyism/Filefile](https://github.com/cobyism/Filefile) — Lists root directory files whose names end in file.

### Useless Libraries

- [jezen/is-thirteen](https://github.com/jezen/is-thirteen) — npm package testing equality to 13.
- [piuccio/cowsay](https://github.com/piuccio/cowsay) — JavaScript talking ASCII cow, based on Tony Monroe's original.
- [needless-org/needless](https://github.com/needless-org/needless) — Library of deliberately pointless functions.
- [theonion/fartscroll.js](https://github.com/theonion/fartscroll.js) — Plays fart sounds while scrolling.
- [blakek/cannot-even](https://github.com/blakek/cannot-even) — Throws an error for even numbers.
- [donavon/undefined-is-a-function](https://github.com/donavon/undefined-is-a-function) — Makes undefined callable as a JavaScript joke.
- [theonion/comcastifyjs](https://github.com/theonion/comcastifyjs) — Intentionally slows image loading on webpages.

### Command Line Tools

- [svenstaro/genact](https://github.com/svenstaro/genact) — Simulated computer activity.
- [mtoyoda/sl](https://github.com/mtoyoda/sl) — Steam locomotive animation for a mistyped ls command.
- [keroserene/rickrollrc](https://github.com/keroserene/rickrollrc) — Terminal rickroll animation and optional audio.
- [klange/nyancat](https://github.com/klange/nyancat) — Terminal Nyan Cat animation.
- [p-e-w/ternimal](https://github.com/p-e-w/ternimal) — Animated Unicode lifeform in the terminal.
- [cbrgm/clickbaiter](https://github.com/cbrgm/clickbaiter) — Generates clickbait technology headlines.
- [sondr3/git-anger-management](https://github.com/sondr3/git-anger-management) — Analyzes how naughty Git projects are.

### Overengineered Solutions

- [EnterpriseQualityCoding/FizzBuzzEnterpriseEdition](https://github.com/EnterpriseQualityCoding/FizzBuzzEnterpriseEdition) — Enterprise architecture applied to FizzBuzz.
- [mame/quine-relay](https://github.com/mame/quine-relay) — Self-reproducing program through 128 languages.
- [tholman/elevator.js](https://github.com/tholman/elevator.js) — Back-to-top scrolling with elevator music.
- [lklynet/hypermind](https://github.com/lklynet/hypermind) — Decentralized counter for instances of its own container and ephemeral chat.
- [MatheusAvellar/brainfuck-game-engine](https://github.com/MatheusAvellar/brainfuck-game-engine) — Work-in-progress game engine targeting Brainfuck.
- [svenstaro/memefs](https://github.com/svenstaro/memefs) — Exposes online memes as a FUSE filesystem.
- [philipl/pifs](https://github.com/philipl/pifs) — Filesystem concept encoding data as positions in pi.

### Programming Languages

- [lhartikk/ArnoldC](https://github.com/lhartikk/ArnoldC) — Action-film dialogue as programming syntax.
- [samshadwell/TrumpScript](https://github.com/samshadwell/TrumpScript) — Satirical programming language.
- [emojicode/emojicode](https://github.com/emojicode/emojicode) — Emoji-based general-purpose language.
- [RockstarLang/rockstar](https://github.com/RockstarLang/rockstar) — Code with rock-lyric-inspired syntax.
- [dogescript/dogescript](https://github.com/dogescript/dogescript) — Meme-inspired language compiling to JavaScript.

### Useless Websites

- [thenithinbalaji/YES-or-NO](https://github.com/thenithinbalaji/YES-or-NO) — Endless binary questions.
- [aurelitec/leavepage](https://github.com/aurelitec/leavepage) — Reacts when a visitor leaves the page.
- [joellijo32/WhyChewThis---Useless-Projects-2.0](https://github.com/joellijo32/WhyChewThis---Useless-Projects-2.0) — Satirical calorie estimates for inedible objects.
- [cute-catgirl/catbox](https://github.com/cute-catgirl/catbox) — Opening a virtual box reveals a cat.
- [Flames-ui/GetUselessNow](https://github.com/Flames-ui/GetUselessNow) — Collection of deliberately pointless interactive experiences.
- [longcatWTF/longcatwtf](https://github.com/longcatWTF/longcatwtf) — Longcat-themed joke website.

### Games Nobody Asked For

- [StoneT2000/Cut-Bread](https://github.com/StoneT2000/Cut-Bread) — Virtual bread slicing with feedback on slice equality.
- [vitalline/Chess](https://github.com/vitalline/Chess) — Collection of absurd chess variants.
- [kurehajime/pong-command](https://github.com/kurehajime/pong-command) — Pong game presented as a command-line pun.

### Pointless APIs

- [turazashvili/brewops](https://github.com/turazashvili/brewops) — Coffee-pot protocol server with telemetry and incident detection.
- [tomdionysus/foaas](https://github.com/tomdionysus/foaas) — REST service for dismissive messages.
- [wh-iterabb-it/meowfacts](https://github.com/wh-iterabb-it/meowfacts) — Returns random cat facts.
- [Tylersuard/yell_at_the_clouds_MCP_server](https://github.com/Tylersuard/yell_at_the_clouds_MCP_server) — Yelling at clouds as a service via MCP.
- [sameerkumar18/corporate-bs-generator-api](https://github.com/sameerkumar18/corporate-bs-generator-api) — Generates random corporate buzzword phrases.

### Artificial Unintelligence

- [runekernal/faas](https://github.com/runekernal/faas) — Detects objects and generates apologies or complaints on their behalf.
- [mrmalayali555/Enne-Kolland-Irikkan-patto](https://github.com/mrmalayali555/Enne-Kolland-Irikkan-patto) — Simulates bureaucratic life histories for ordinary objects.
- [Pournami-Prakash/Coffee-Roast](https://github.com/Pournami-Prakash/Coffee-Roast) — Neural networks judge coffee photos and return memes.

### Browser Extensions

- [panicsteve/cloud-to-butt](https://github.com/panicsteve/cloud-to-butt) — Replaces the phrase the cloud with my butt.
- [ericwbailey/millennials-to-snake-people](https://github.com/ericwbailey/millennials-to-snake-people) — Satirical substitutions for references to millennials.
- [martenbjork/github-xp](https://github.com/martenbjork/github-xp) — Windows XP styling for GitHub; removed from Chrome Store.

## Join the review

Pick one [source snapshot](data/review.md), trace a joke to the line that makes it work and [send the evidence](CONTRIBUTING.md). Or [suggest a project](https://github.com/RockLeeLegacy/awesome-useless/issues/new?template=suggest-project.md). A single link and a clear observation are enough for a first review.

Original collection and demo material are covered by [CC0](LICENSE). Upstream authors retain their own terms.
