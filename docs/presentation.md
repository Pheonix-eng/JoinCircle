# Homepage walkthrough | Levi Andreas

## Why this page?

The first task for a visitor is to find an event that fits. On the homepage I can show two ways to do that, by searching for a particular interest or by browsing a category. The Safety page would let me demonstrate the navigation problem, but the homepage also gives me a form, cards and several layouts to explain.

## Analysis and process

The homepage serves adults looking for in-person social experiences. It moves from discovery to an explanation of booking, then addresses safety and account creation. The main navigation stays visible while scrolling. The footer groups event, member and policy links. The calendar logo and icons do most of the visual work. There is no large hero photograph.

I reviewed the recorded browsing session and used screenshots at desktop, tablet and phone sizes to map the sections. The reference uses Inter, heavy tightly spaced headings, purple calls to action, a purple-to-pink text gradient and a dark safety panel. At 1,348 pixels the content container measures 1,140 pixels with 12 pixels of padding on each side. The search form is 920 pixels wide.

The implementation starts with semantic HTML and a native search form. CSS Grid handles columns, Flexbox aligns the header and buttons, and JavaScript handles menu state. These tools keep the page easy to run and explain without a framework or build process. AI assistance was used for implementation, analysis and test preparation. Review each file and rehearse the demo before presenting.

## Demonstrate the code

1. Open dist/index.html. Explain how the header, main sections and footer match the visitor's journey. Point out the real headings, links and labels.
2. In styles.css, find h1 span. The gradient is painted behind the text and clipped to the shape of the letters. The font scales with viewport width within limits set by clamp().
3. Resize from 1,348 to 768 to 390 pixels. The form stacks before the cards become a single column. Explain why changing all grids at one width would differ from the original.
4. Open the phone menu and press Escape. In app.js, setMenu changes the CSS class and aria-expanded together. Returning focus lets a keyboard user continue from the button.
5. Search for board games under Friends. In index.html, the input and select names become URL parameters. The official directory handles results. Use Back to return. For an offline demo show the test instead.
6. Open docs/comparison.html. Point out the mobile text wrapping, then compare the safety panel and footer.

## Challenges and differences

One extra line of phone text pushed the search form down by 38 pixels. Switching to the Inter Latin variable file and adjusting paragraph width, size and leading brought it within one pixel at 390 pixels. The reference has no upcoming events, so static data reproduces that state. The demo also identifies itself in the footer. Some small spacing, icon and shadow differences remain.

## Recommendations for a later version

- On the original Safety page, the active highlight disappears when the pointer leaves. Use aria-current="page" on that page’s Safety link and style it separately from hover. The homepage links out to Safety, so it should not mark Safety as active.
- Replace the visitor-facing instruction about publishing through the admin dashboard with a message inviting people to check back for dates.
- Distinguish free registration from per-event ticket costs before checkout. Avoid advertising unverified subscriptions. A separate mock-up could show a sample $20 ticket dropping to $18 after a 10% discount.
- Keep Alberta branding and the proposed 18+ demo policy in a separate concept. The reference version retains British Columbia and 19+.

## Reflection prompt

Practise explaining one skill you can now demonstrate, such as measuring how a font change affects the next section, using the keyboard to test menu focus, or intercepting a search request in a test. Choose the example you can reproduce yourself.
