<h1 align="center">Afterglow</h1>
<p align="center"><em>Light a memory. Leave it on the map.</em></p>
<p align="center">
  <a href="https://imfaiqahmd.github.io/afterglow/"><strong>Open the live map →</strong></a>
  &nbsp;·&nbsp;
  <a href="media/Afterglow_Concept.pdf">Concept PDF</a> · <a href="https://imfaiqahmd.github.io/afterglow/mirror/">Interactive mirror</a> · <a href="media/Afterglow_Launch_Film.mp4">Launch film</a> · <a href="media/Afterglow_Launch_Film_Vertical.mp4">Vertical cut (1080×1920)</a> · <a href="media/Afterglow_Story_Unsent.mp4">Story: Unsent (1080×1920)</a> · <a href="media/Afterglow_Story_JustNow.mp4">Story: Just now (1080×1920)</a> · <a href="media/Afterglow_Story_Birthday.mp4">Story: Their birthday (1080×1920)</a> · <a href="https://www.figma.com/design/HEEUQaNoBpEpDli3PRpox6">UX Figma</a> · <a href="https://www.figma.com/design/mxPNTovgKmJ1oRIFaaXrbw">UI Figma</a> · <a href="https://imfaiqahmd.github.io/afterglow/gallery/">Gallery</a>
</p>

<p align="center"><img src="docs/map.jpg" alt="Afterglow world map with glowing memory lights" width="900"></p>

## What is Afterglow?

Afterglow is a memorial world map. Anyone can place a small light for someone they miss: a mother, a father, a friend, a mentor. Each light holds a name, a few words, a place and, if you want, the song that brings that person back.

It runs as a single web page. There is nothing to install and no account to create.

## Why I built it

Grief is usually private and usually local. A grave is in one cemetery, a photo is on one phone, and the people who loved someone are often in different countries. Afterglow came out of the course "Redesign Death" with one question: what if remembering someone took three taps and left a small light on a map that anyone, anywhere, could find?

It is deliberately quiet. No account, no feed, no likes. Public memories sit on one shared world map. Private Memory Circles are for family and friends, shared by link or QR code. Comments exist only inside circles.

## Features

- **World map of lights.** Every memory is a glowing pin, grouped into clusters when you zoom out. A live counter shows how many lights are shining.
- **Share a memory in three steps.** Search a country or city, place the pin, write your words.
- **Spotify tracks.** Attach a song and press play inside the memory.
- **Relations with their own colour.** Mother, Father, Friend and Mentor, with quick-jump chips in the search.
- **Light it up.** Visitors can light a memory to show they were here too.
- **Next and previous.** Walk from one memory to the next, either worldwide (nearest first) or inside a private circle.
- **Private Memory Circles.** Keep a map just for your people. Share it through a private link or a QR code. Comments exist only inside private circles.
- **Story export.** Save any memory as a 1080 × 1920 image with the cover art, coordinates and the Afterglow logo.
- **English and Deutsch**, light and dark theme, desktop and mobile.

<p align="center">
  <img src="docs/memory.jpg" alt="A memory popup with next and previous tabs" width="640">
  &nbsp;
  <img src="docs/story.jpg" alt="A memory exported as a story image" width="240">
</p>

## Private Memory Circles

A circle is a second map that lives in the visitor's own browser. To share it, Afterglow encodes the circle into a link (`#map=…`) and a QR code. Whoever opens the link sees the circle. The data is never sent to a server.

## Built with

- One file: `index.html` (HTML, CSS and vanilla JavaScript)
- [Leaflet](https://leafletjs.com/) and Leaflet.markercluster for the map
- CARTO / OpenStreetMap tiles
- Spotify embeds and oEmbed for tracks and cover art
- Hosted on GitHub Pages

## Run it locally

```bash
git clone https://github.com/imfaiqahmd/afterglow.git
cd afterglow
# open index.html in your browser, or serve it:
python3 -m http.server 8000
```

## Repository

| Path | What it is |
| --- | --- |
| `index.html` | The whole site |
| `media/` | The launch film |
| `docs/` | Screenshots used in this README |

## Privacy

Spotify embeds load content from Spotify when a memory with a song is opened. Map tiles come from CARTO and OpenStreetMap. Public memories on the world map are stored in a small hosted database. Private circles stay in the browser and in the links you share.

## License

The code is released under the [MIT License](LICENSE). The Afterglow name, logo, films, posters and other design assets in `media/`, `docs/` and `gallery/` are © 2026 Faiq Ahmed, all rights reserved, unless a file says otherwise.

---

<p align="center">Made with care by <a href="https://github.com/imfaiqahmd">@imfaiqahmd</a>.</p>
