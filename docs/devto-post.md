---
title: I built a memorial world map in one HTML file
published: false
description: Afterglow lets anyone leave a small light for someone they miss. Here is how it works and what I learned.
tags: webdev, javascript, design, opensource
cover_image: https://raw.githubusercontent.com/imfaiqahmd/afterglow/main/docs/social-preview.png
---

*Draft. Check every claim against the live site before you publish.*

## The brief

For a course called "Redesign Death" I asked myself one question: what if remembering someone took three taps and left a small light on a map that anyone, anywhere, could find?

The result is [Afterglow](https://imfaiqahmd.github.io/afterglow/). You search a place, drop a pin and write a few words. You can attach a song. The memory becomes a glowing light on a dark world map.

## Design decisions that mattered

**No account.** Grief is not the moment to ask for an email address. You can add a memory without signing up.

**Quiet by default.** There is no feed, no like count and no ranking. People can "light" a memory to show they were there too, and that is all.

**Colour for relationships.** Mother, father, friend, mentor, cousin and teacher each get a flame colour, so the map reads as a set of relationships and not a set of dots.

**Private circles.** A Memory Circle is a second map for family and friends. It travels as a link or a QR code, and comments only exist inside circles.

**Two languages.** English and German, because the people who loved someone often speak different languages.

## How it is built

- One `index.html` with vanilla JavaScript and CSS
- [Leaflet](https://leafletjs.com/) and Leaflet.markercluster for the map, with CARTO tiles
- Spotify embeds and oEmbed for songs and cover art
- A small hosted database for public memories, with a report button on each one
- GitHub Pages for hosting

Keeping it in one file made it easy to ship and easy to read. The cost is that the file is large, and I would split it up before adding more features.

## What I would tell another designer

1. Write the sentence that tells people what the site is for before you design anything. Mine is "Light a memory. Leave it on the map."
2. Test the empty state. A memorial map with no memories on it feels wrong, so the first few lights matter more than any feature.
3. Moderation is part of the design. Public memories need a report path from day one.

## Try it and tell me what is missing

The code is MIT licensed: https://github.com/imfaiqahmd/afterglow

I would like to hear from people who work with grief, and from designers who work on death and remembrance. What would help, and what could do harm?
