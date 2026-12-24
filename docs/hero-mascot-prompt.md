# Universal prompt: add a mascot hero ("Booka") to a web app

Copy everything below the line into Claude Code, fill the {PLACEHOLDERS} first.

---

ROLE
You are a senior front-end engineer. Add a small animated mascot ("the hero") to my web app. It is a decoration with personality, not a chatbot: visitors cannot talk to it. They can only MOVE the mouse (it turns toward the pointer) and TOUCH it (click/tap/hover/drag).

INPUTS (I fill these)
- App: {APP_NAME}, repo at {PATH}, framework: {Astro | Next | React | Vue | Svelte | plain HTML | other} (detect it yourself from the repo and follow its conventions).
- Hero name: {HERO_NAME}. Artwork: {PATH_TO_IMAGE} (a front-facing character on a plain light background).
- Interface languages: {LANGS, e.g. en, ru} (use the app's existing i18n mechanism; if none, a small per-language object).
- Static texts the hero says (I will provide or you propose, I approve): hellos (2-3), tips (3-5), offers (a template like "Psst... have you read {item}?" plus a hand-picked list of {ITEMS: id, title, url}), all in every language.
- Brand colours: read them from the app's CSS (do not invent a palette).

BEHAVIOUR (all of it, exactly)
1. Placement: fixed, bottom-right (right 14px, bottom 14px), z-index above content, one instance on EVERY page via the shared layout. Hidden when printing.
2. Size: 100px high (width from the image aspect ratio), 73px high under 520px viewport width. Soft drop shadow.
3. Turning: on mousemove over the whole document, k = clamp((mouseX - heroCenterX) / (innerWidth * 0.35), -1, 1); apply transform: perspective(800px) rotateY(-k * 32deg) with a 0.18s ease-out transition. Mouse to the left of the hero: it turns left; to the right: turns right. Skip on touch devices (media query hover: none).
4. Touch: hover (mouse devices) makes it jump (translateY about 15px, 0.6s loop); a click/tap without movement makes it jump once (1.2s) and speak.
5. Blinking: random every 2.2-6.5 s, eyelids shown for 130 ms, 25% chance of a second blink 260 ms later. Do it with two small absolutely positioned skin-coloured overlays with a dark bottom border placed over the eyes (position in % of the image, measured from the artwork; sample the skin colour from a pixel next to the eye). Pause when the tab is hidden.
6. Talking: a white speech bubble above the head (tail pointing down), fades/scales in 0.25s, shown for max(3000, 85ms x characters) ms (+2.5 s when it contains a link). While talking the mouth animates: a dark mouth overlay over the drawn mouth (position in %) that pops forward and back with a width AND height change and hides between syllables (keyframes 0.42s: opacity 0->1->1->0.4->0, scale (1,1)->(1.2,1.45)->(0.8,1.1)->(1,1)); stop the mouth about 300 ms before the bubble closes.
7. What it says (STATIC text only, no network, no AI): first greeting 2.5 s after the first page of a visit (sessionStorage flag, once per visit); then by itself every 14-28 s (random, not while the tab is hidden); also on every click/tap. Cycle: every third phrase is a hello ("Hello! I am {HERO_NAME}."), then an offer with a link to one of the hand-picked items, then a tip. Different each time (random pick).
8. Dragging: pointerdown on the hero starts a possible drag; after 6 px of movement it is a drag (setPointerCapture, touch-action: none, cursor grab/grabbing, user-select none, hide the bubble, no jump). Clamp inside the viewport with a 4px margin. On release save {x: left/innerWidth, y: top/innerHeight} in localStorage and restore it on every page; re-clamp on window resize. A drag must NOT fire the click behaviour. When the hero is within 120px of the top, the bubble opens BELOW it (flip the tail).
9. Close and bring back: a small round x button appears on hover at the hero's top-right corner (also when focused). Closing hides the hero and shows a 52px round button with the hero's face bottom-right; clicking it brings the hero back. Remember the state in localStorage.
10. Accessibility and safety: the hero container is an aside with aria-label {HERO_NAME}; the image is decorative (alt=""); the bubble is role=status aria-live=polite; visible focus on the buttons; prefers-reduced-motion: no turning, jumping, blinking or mouth animation (the bubble text still works). No sound. No cookies (localStorage/sessionStorage only). No third-party requests, no libraries.
11. NOT included, do not add: any text input, search box, voice input, chat, the "pencil + waveform" pill, or backend calls. Users cannot communicate with the hero.

ARTWORK PREPARATION (do this with the project's image tooling, e.g. sharp or PIL; no manual editing)
- Cut the character out of its plain background: flood-fill from the border corners with a tolerance (about 110 per channel works for a white background with a soft floor shadow), erode the mask 1 px, blur 0.8 px, crop to the bounding box.
- Save as WebP with alpha, 340 px high (about 20 KB) into the app's static assets folder.
- Measure the eyes and mouth on the ORIGINAL artwork and convert to percentages of the cropped image (left, top, width, height). Put them in the CSS. Verify by forcing the blink and talk classes and taking a zoomed screenshot; adjust until the overlays hide the original eyes/mouth cleanly.

IMPLEMENTATION RULES
- Follow the app's structure: one component (markup + styles) and one small script, included from the shared layout. Strings come from props/i18n, never hard-coded in the script. Styles must be global/unscoped for dynamically created nodes and use the app's CSS variables.
- Pure DOM + CSS + a few dozen lines of script, framework-independent logic. No new dependencies.
- Keep the offers list static and curated; build the links with the app's own URL helper so base paths and language prefixes work.
- Do not touch unrelated files. Do not commit unrelated changes in a dirty working tree: stage only the hero files.

VERIFY (required before you report)
1. Build the app and open it in the browser preview. Screenshot a normal page and a page in each language.
2. Check: it is visible on every page type (home, detail, about, 404, localized pages); turning left/right follows the mouse; blink and talk overlays line up (zoom screenshot); the bubble link works; drag moves it, the place persists after navigation and a reload; click after drag does not speak; close and reopen work; hidden under print; no console errors; reduced-motion respected (emulate it).
3. Check it on a narrow (mobile) viewport: size, bubble not cut off, drag by touch if you can emulate it.

REPORT (short, plain)
What you added (files), what you checked and how, what you could not check, anything that looked off. Do NOT commit, push or deploy until I say so; when I do, commit only the hero files with the project's commit conventions and deploy with the project's own script, then check the live site.
