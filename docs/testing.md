# Test record | December 17, 2026

Full-page Chromium captures use CSS pixels at scale 1. The viewport heights below are the starting window heights. Each screenshot extends through the footer.

| Viewport | Original form top | Recreation form top | Original footer top | Recreation footer top |
| --- | ---: | ---: | ---: | ---: |
| 1348 × 850 | 579 | 577 | 3090 | 3083 |
| 768 × 1024 | 430 | 438 | 3469 | 3497 |
| 390 × 844 | 507 | 506 | 4649 | 4653 |

Chromium 158 passed horizontal overflow and navigation visibility checks at widths 320, 360, 375, 390, 414, 576, 768, 820, 991, 992, 1024, 1199, 1200, 1348, 1440 and 1920. The tests checked menu opening, Escape, focus return and outside click at narrow widths. Images loaded and no page script errors were recorded. Link destinations were checked structurally. An intercepted search for board games in Friends produced the expected URL without sending test data to the live service.

Firefox ESR 153.5.1 passed horizontal overflow checks at 390, 768 and 1348, plus menu open and Escape at the smaller widths. These are desktop browser viewport tests. Physical touch devices, Safari, external account flows and payment processing were not tested.

## Repeat the tests

Run from the project root. Use Python with Playwright installed and run python -m playwright install chromium, then python tests/check.py. Alternatively set CHROMIUM_PATH to a compatible Chromium executable. This refreshes the developed PNGs. To repeat the Firefox check, install puppeteer-core@26.3.0 using npm, set FIREFOX_PATH to the Firefox executable and run node tests/firefox.mjs. Test packages are optional and are not used by the homepage.

One finding from the full-page comparison is that the original phone capture spans 402 pixels at a 390-pixel viewport. The recreation spans 390 pixels. The 12 additional pixels in the original suggest horizontal overflow at that width. The exact element responsible has not been isolated. Both files are preserved uncropped.
