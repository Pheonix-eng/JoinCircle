# JoinCircle | Homepage recreation

Levi Andreas · Software Programming practicum · December 17, 2026

An independent front-end study of the [JoinCircle homepage](https://www.joincircle.ca/). The task covers one public page. The page introduces hosted social events to adults who want to meet friends, explore dating or connect over shared interests.

## Run it

Extract the ZIP and double-click [dist/index.html](dist/index.html). No build, API key, database or package installation is needed. To serve it locally, run `python -m http.server 8000 --directory dist` in the project root and visit http://localhost:8000/.

Open [the screenshot comparison](docs/comparison.html) in a browser to compare both versions at three widths. [Presentation notes](docs/presentation.md) include the analysis, development process, suggested improvements and a demonstration script. [Test notes](docs/testing.md) document coverage and limitations.

## What works

- Tap the menu below 992 px. Escape closes it and restores focus. The logo returns to the top.
- Search by keyword and category or select a card. The native form sends q and category to the original public events directory. Submitting a search shares those two fields with JoinCircle.
- Navigation, sign-up, login, tickets and safety links leave the student page for the official website. Use example searches only. The project collects no passwords or payments.
- The three counts and empty state reflect the reference capture. They do not update with live bookings.

## Project map

| File | Purpose |
| --- | --- |
| dist/index.html | Semantic structure, navigation, form and content |
| dist/styles.css | Type, colours, spacing, grid, responsive breakpoints and focus states |
| dist/app.js | Mobile disclosure menu and keyboard controls |
| dist/assets/ | Local type, brand artwork, icons and licence notices |
| docs/ | Three original captures, three recreation captures and project notes |
| tests/ | Optional Chromium and Firefox checks |

## Attribution and scope

The visual design, reference screenshots, event copy and [brand image](https://www.joincircle.ca/assets/img/joincircle-icon.png) belong to JoinCircle or their respective holders. This is an unofficial educational recreation. The HTML, CSS and JavaScript were written independently using visual references, measurements and public link destinations. The public site's application source and styles are not bundled. Inter Latin variable comes from @fontsource-variable/inter under the SIL Open Font License. Bootstrap Icons 1.11.3 are used under MIT. Their notices are in dist/assets. Review permission for brand assets before public distribution.

## Repository and demonstration

The working branch is main. The Git history is supplied separately as a portable bundle. After the private repository is created, use `gh repo view --json url --jq .url` from the clone to get its URL and give the reviewer access. A local demo works offline except for outbound links. Only dist/ needs to be served for a hosted demonstration.
