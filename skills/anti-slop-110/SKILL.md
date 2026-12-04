---
name: anti-slop-110
description: "Comprehensive 110-point anti-slop and real-dev engineering checklist covering aesthetics, copy, UX states, motion, mobile, security, micro-craft, accessibility, performance, payments, and launch readiness."
---

# Anti-Slop 110: Real-Dev Engineering & Design Checklist

Use this skill when auditing, designing, building, or doing a pre-ship review of an existing codebase, website, or web/mobile application.

## How to Conduct an Audit With This Checklist

1. **Prioritize High-Impact Fixes First**:
   - **P0 Criticals (Security & Data Integrity)**: Fix client-side trust bugs (#31), IDOR (#32), rate-limiting (#37), open redirects (#77), race conditions (#35), and payment idempotency (#82).
   - **P1 Core UX & Usability**: Fix duplicate form submissions (#15), state wiped on refresh (#16), happy-path-only missing states (#14), mobile overflow (#27), and tap targets (#28).
   - **P2 Aesthetic & Copy Polish**: Replace AI gradient/glassmorphism clichés (#1, #2), buzzwords (#9), washed-out text (#6), and uncalibrated typography (#5).
   - **P3 Micro-Craft & Launch Polish**: Optical alignment (#88), non-tabular numbers (#91), favicon/OG social cards (#39, #40), and error boundaries (#103).
2. **Avoid Over-Engineering Small Projects**:
   - For a simple static page, landing page, or tiny internal tool, respect Checkpoint #62 (*Do not over-engineer simple pages*). Never introduce heavy state machines or complex abstraction layers when clean semantic HTML/CSS and minimal scripts suffice.
3. **Structured Review Output**:
   - Run a targeted pass across the relevant categories, call out the violated checkpoint numbers with file paths, and provide surgical diffs to resolve them.

---

## The 110 Checkpoints

### 1. Visual Design & Aesthetics (#1–#8)
1. **Default Purple/Indigo Gradients**: AI frequently defaults to `#6366f1`-to-`#a855f7` glows or gradients. Real builds use intentional palettes (warm paper, crisp monochrome, earthy neutrals, or a deliberate brand accent).
2. **Glassmorphism & Neon Glow Everywhere**: Slapping `backdrop-blur` and neon borders onto every card. Real sites use subtle borders (`1px solid`), clean contrast, and intentional elevation hierarchy.
3. **Cookie-Cutter 3-Column Bento Grid**: Every feature section is three equal boxes with an icon, bold title, and 2-line blurb. Real sites vary layout rhythm based on content (asymmetric splits, editorial sections, interactive previews).
4. **Generic Icons on Every Line**: Putting sparkles, rockets, or shield icons next to every bullet point. Real designers only use icons where they improve scannability or affordance.
5. **Uncalibrated Default Font Pairing**: Generic `Inter` or `Plus Jakarta Sans` with zero typographic tuning. Real builds tune display tracking (e.g., `-0.03em`), line-height, and `tabular-nums`.
6. **Weak Contrast / Washed-Out Grey Text**: Low-contrast muted grey text on light or dark surfaces that strains readability. Real builds respect contrast ratios (WCAG AA `4.5:1` for body text).
7. **Generic Stock Photos & Broken Avatars**: Placeholder smiling office stock photos or broken image links. Real sites use authentic product visuals, clean SVGs, or proper fallback initials/states.
8. **Colored Left Accent Stripe on Every Card**: Putting a `4px` colored border on the left side of every card—a classic generic AI dashboard tell.

### 2. Copywriting & Content (#9–#13)
9. **AI Buzzword Soup**: Overusing words like "Elevate", "Seamless", "Unlock", "Empower", "Next-Gen", "Revolutionize", or "Crafted with passion". Real copy states clearly and plainly what the product does.
10. **Fake Personas & Testimonials**: Generic names like "Sarah Jenkins, CEO at Acme Corp", "John Doe", or "Alex Rivera". Real sites either show real user feedback or omit fake social proof until real users exist.
11. **Repetitive AI Phrasing & Em-Dash Cadence**: Formulaic contrasts and rhythmic filler in every paragraph. Real human writing is direct, specific, and natural.
12. **Unverified Placeholder Metrics**: Throwing "10,000+ Happy Users", "99.9% Uptime", or "4.9/5 Rating" onto landing pages with no real basis.
13. **Robotic Error & Status Messages**: Generic "An unexpected error occurred" everywhere instead of actionable copy like "UPI ID must be 12 digits" or "Connection lost—retrying...".

### 3. UX, States & Interaction (#14–#22)
14. **Happy-Path-Only UI**: Designing only when data is already loaded. Every list or view should account for 4 states: Loading (skeletons), Empty (first-time/no results), Error (with retry), and Populated.
15. **Duplicate Submissions on Double-Click**: Submit buttons don't lock or show loading state, allowing accidental double orders or duplicate requests. Real builds guard submissions with pending/disabled states.
16. **State Wiped on Page Refresh**: Filters, search queries, or active tabs vanish on reload (`Cmd/Ctrl + R`). Real apps sync shareable/filter state in URL query params where appropriate.
17. **Dead Links & No-Op Buttons**: Footer links (`Privacy`, `Terms`, socials) pointing to `#` or 404s, or buttons that look interactive but do nothing.
18. **Missing Optimistic UI**: Actions like liking, bookmarking, or toggling items feel sluggish because the UI waits for a round-trip with no instant feedback or rollback on error.
19. **Modals That Ignore `Esc` or Backdrop Click**: Popups trap users until they hunt for a tiny close icon, with no `Esc` key or outside-click dismissal.
20. **Browser Back Button Trap**: Opening a modal or drawer and pressing Back navigates away from the page instead of closing the overlay cleanly.
21. **Broken Keyboard Submit (`Enter` Key)**: Typing into a form or search input and pressing `Enter` fails to submit or trigger the primary action.
22. **Lost Scroll Position**: Scrolling down a feed or list, opening an item, and going back drops the user at the top instead of restoring scroll position.

### 4. Motion & Animations (#23–#26)
23. **Heavy, Dizzying Entrance Animations**: Every block flying up `50px` over a full second on scroll, making the page feel slow or nauseating. Good motion is subtle, snappy (`150ms–250ms`), and purposeful.
24. **Layout Shift / Jitter (CLS)**: Images, embeds, or fonts loading late and pushing content around unexpectedly. Reserve space with explicit aspect ratios or skeletons.
25. **Ignoring `prefers-reduced-motion`**: Running heavy motion even when the user or OS requests reduced motion.
26. **Main-Thread Scroll/3D Jitter**: Updating React state on every scroll pixel or running unthrottled heavy loops that drop frame rates. Prefer GPU-friendly `transform` and `opacity`, `requestAnimationFrame`, and debouncing.

### 5. Mobile & Responsiveness (#27–#30)
27. **Unintended Horizontal Overflow (`overflow-x`)**: Elements or wide text pushing past the viewport on mobile screens.
28. **Tiny Tap Targets**: Buttons or icon controls too small for comfortable thumb tapping on phones. Aim for at least `40x40px`–`44x44px` interactive hit areas.
29. **On-Screen Keyboard Covering Inputs**: Mobile keyboards overlapping bottom inputs or chat boxes without scrolling or adjusting layout cleanly.
30. **Hover-Only Interactions**: Menus, tooltips, or actions only reachable via mouse hover, leaving mobile/touch users unable to access them.

### 6. Architecture, Security & Data (#31–#38)
31. **Trusting Client-Sent Prices, Roles, or Totals**: Accepting prices, discounts, or privileges from the browser instead of computing/verifying them server-side.
32. **Missing Authorization / Ownership Checks (IDOR)**: Allowing a signed-in user to read or modify another user's order, record, or private data by changing an ID.
33. **Unbounded Queries (`SELECT *` Without Limits)**: Fetching entire tables on every request instead of filtering, paginating, or limiting rows.
34. **Missing Input Length & Schema Validation**: Accepting 50,000-character strings or arbitrary payloads without strict validation (e.g., Zod) and max length caps.
35. **Race Conditions on Shared State/Stock**: Concurrent requests buying the last item or updating status simultaneously without atomic database checks/transactions.
36. **Public URLs for Sensitive Files**: Exposing payment proofs, ID documents, or paid digital files via public unauthenticated links.
37. **No Rate Limiting**: Allowing unlimited login attempts, OTP guesses, message spam, or API abuse without per-key/IP/user rate limits.
38. **Hardcoded Secrets, Seed Passwords, or Admin Emails**: Leaving test credentials, secrets, or hardcoded admin emails in source code.

### 7. Browser Polish, SEO & Production Hygiene (#39–#45)
39. **Default Page Title & Favicon**: Every route showing a generic starter title or missing per-page metadata.
40. **Missing or Broken OpenGraph / Social Cards**: Sharing links in chat apps shows no title, description, or preview image.
41. **Missing `robots.txt` / `sitemap.xml`**: No crawl guidance for public routes vs. private/admin/API routes.
42. **Stripped Focus Rings (`outline: none` With No Replacement)**: Removing browser focus outlines so keyboard users cannot see where focus is.
43. **Console Errors & Hydration Mismatches**: Shipping with red console errors, React hydration warnings, or failed network requests.
44. **Aggressive Background Polling**: Polling servers every few seconds even when the browser tab is hidden, wasting quota and battery.
45. **Zero Automated Tests on Critical Logic**: No unit or integration tests guarding auth, permissions, pricing, or state transitions against regressions.

### 8. Micro-Craft, Edge Cases & Real-World Polish (#46–#62)
46. **Missing Keyboard Shortcuts / Ergonomic Flow**: No quick focus/search shortcuts (like `/` or `Cmd/Ctrl + K`) or clunky tab/enter navigation in multi-step flows.
47. **Clunky Copy-to-Clipboard UX**: Copying codes, IDs, or snippets lacks clear "Copied" feedback or accidentally copies extra characters/line prefixes.
48. **Raw Dates, Wrong Timezones, or Awkward Currency Formatting**: Showing raw ISO timestamps or unformatted numbers instead of clear dates, relative times, and proper currency (`₹` / locale formatting).
49. **Un-debounced Search & Whitespace Chaos**: Firing a request on every single keystroke or breaking when inputs contain leading/trailing spaces.
50. **Broken List/Pagination Memory**: Losing pagination or scroll place when returning from a detail view, or rendering huge lists all at once.
51. **Stretched or Squished Images**: Missing aspect-ratio framing (`object-cover` / proper container ratios) distorting faces or products.
52. **Bloated Inline SVGs & Mixed Stroke Weights**: Pasting huge raw SVGs or mixing inconsistent icon stroke weights across the UI.
53. **Broken Print / Receipt / Export Layout**: Printing or saving a summary/receipt cuts off content or renders ugly layout artifacts.
54. **Poor Offline or Slow-Connection Handling**: Hanging forever or failing silently when network drops instead of showing clear retry/offline feedback.
55. **Harsh Session Expiry Experience**: Failing silently or losing form drafts when a session expires instead of prompting cleanly to sign back in.
56. **Unclear Destructive Actions or Confirmation Fatigue**: Irreversible deletes happening with zero warning, or trivial actions spamming annoying modals.
57. **Premature Validation or Hidden Errors**: Showing red errors before a user finishes typing, or failing to scroll/focus the first invalid field on submit.
58. **Theme Flash on Load (FOUC)**: Brief blinding light/dark flash before theme preference applies on initial load.
59. **Blocking Third-Party Scripts**: Heavy external scripts slowing down first paint or blocking interactivity.
60. **Dead-End Screens Without Next Actions**: Empty or error screens leaving the user stuck with no clear button or path forward.
61. **Inconsistent Spacing Rhythm**: Random ad-hoc margins/paddings instead of a consistent spacing scale.
62. **Over-Engineering Simple Pages**: Adding heavy abstractions, complex state machines, or bloat to simple static pages or small forms.

### 9. Accessibility & Real Human Inclusion (#63–#68)
63. **Broken Keyboard Tab Order & Focus Traps**: Focus jumping erratically, getting stuck behind closed modals, or failing to trap focus inside open dialogs.
64. **Missing Skip-to-Content Link**: No keyboard-accessible skip link at the top of pages to bypass repetitive navigation links.
65. **Missing `aria-label` / `alt` Text**: Icon-only buttons or meaningful images lacking accessible labels for screen readers.
66. **Color-Only Status Indicators**: Relying solely on red vs. green color without icons or text labels, hurting color-blind users.
67. **Layout Breakage at 200% Zoom**: Text overlapping or controls clipping off-screen when zoomed to 200%.
68. **Non-Semantic `<div>` Soup**: Using `<div>` for everything instead of semantic elements (`<header>`, `<nav>`, `<main>`, `<section>`, `<button>`, `<label>`).

### 10. Performance, Real Devices & Network Reality (#69–#74)
69. **Heavy JS Bundle Bloat**: Pulling in huge libraries for minor effects, causing lag on mid/low-end phones.
70. **Uncompressed / Oversized Media**: Serving multi-megabyte raw images instead of compressed `WebP`/`AVIF` with responsive sizing and lazy loading.
71. **Font Bloat & FOUT/FOIT Issues**: Loading too many font families or weights, slowing text rendering.
72. **React Effect / Listener / WebGL Memory Leaks**: Forgetting cleanup functions for event listeners, timers, intervals, or 3D/canvas resources on unmount.
73. **N+1 Query Patterns**: Running separate database queries per item in a list instead of batching or joining efficiently.
74. **Missing Caching for Static/Reference Data**: Re-fetching unchanging lists or public data unnecessarily on every request.

### 11. Deep Security & Abuse Prevention (#75–#81)
75. **XSS via Unsanitized User Content**: Allowing injected HTML/scripts in user-generated bios, comments, or descriptions to execute in other browsers.
76. **Weak Cookie Security Flags**: Missing `HttpOnly`, `Secure`, or appropriate `SameSite` settings on auth/session cookies.
77. **Open Redirects**: Redirecting to arbitrary external URLs from query parameters (`?next=...` or `?redirect=...`) without validating relative/allowed paths.
78. **Account Enumeration Leaks**: Revealing whether an email exists during login, signup, or password reset responses.
79. **File Upload Spoofing & Oversized Uploads**: Trusting file extensions alone without checking actual file type/content or enforcing size limits.
80. **Unprotected Cron or Webhook Endpoints**: Leaving background maintenance or webhook routes callable without verifying a secret/signature.
81. **Leaking Stack Traces or Internal Errors in Production**: Exposing raw SQL errors, stack traces, or internal paths to end users.

### 12. Real-World Product & Payment Edge Cases (#82–#87)
82. **Missing Idempotency on Order/Payment Actions**: Retry or flaky connection creating duplicate orders or double-charging intent.
83. **Timezone & Clock Mismatches**: Mixing local time, UTC, or client clocks in expiry timers, daily limits, or timestamps.
84. **Floating-Point Money Bugs**: Using float math for currency (`0.1 + 0.2`) instead of integer minor units (e.g., paise/cents) or exact decimal handling.
85. **Weird / Extreme User Inputs**: Blank/whitespace-only names, emojis, unbreakable long strings without spaces, or varied phone/ID formats.
86. **Concurrent Edit Overwrites (Last-Write-Wins)**: Two tabs or sessions overwriting each other's changes silently.
87. **Hard Crash When Third-Party Services Fail**: App white-screening when an external image host, font CDN, or API is down or slow.

### 13. Design Craft Details (#88–#95)
88. **Mathematical vs. Optical Alignment**: Centered icons/play triangles looking slightly off-center optically until subtly nudged.
89. **Non-Concentric Border Radii**: Inner elements/cards having mismatched corner radii relative to outer containers and padding.
90. **Harsh Opaque Borders Instead of Subtle Hairlines**: Using heavy solid borders where translucent hairline borders blend cleanly across themes.
91. **Non-Tabular Numbers in Counters/Prices/Timers**: Digits shifting horizontally as numbers or countdowns tick.
92. **Unhandled Long Titles/Badges**: Long names or tags breaking card rows instead of truncating cleanly with full text accessible.
93. **Empty States With No Guidance**: Showing a bare "Nothing here" message instead of helpful context and a clear next action.
94. **Inconsistent Icon Style & Voice**: Mixing outline/filled icon styles or shifting tone awkwardly across screens.
95. **Missing Cursor & Selection Polish**: Missing `cursor-pointer` on interactive controls, missing `cursor-not-allowed` on disabled buttons, or accidental text selection on interactive tabs/buttons.

### 14. Engineering Hygiene & Maintainability (#96–#102)
96. **Duplicated / Drifting Validation Schemas**: Frontend and backend rules disagreeing on allowed values or lengths.
97. **Unhelpful Error Logs**: Generic `console.error("err")` without route, action, or context needed to debug production issues.
98. **Giant Unscoped Commits**: Mixing unrelated changes into huge commits that are hard to review or revert.
99. **Unsafe Schema Changes Without Backups**: Modifying database schemas without backups or safe migration steps.
100. **Missing Health Check Route**: No lightweight endpoint to verify app and database health.
101. **Local vs. Production Environment Drift**: Behavior differing unexpectedly between local dev and deployed production.
102. **Leftover Dead Code & Unused Packages**: Keeping abandoned components, dead routes, or unused dependencies around.

### 15. Launch & Real-User Readiness (#103–#110)
103. **Missing Custom 404 / Error Boundaries**: Raw default error screens instead of helpful branded fallbacks with a way back.
104. **Missing Trust, Legal & Support Info**: No clear terms, privacy details, or contact/report path—especially when handling user data or payments.
105. **Poor Email Deliverability / Formatting**: Auth or notification emails landing in spam or looking broken on mobile clients.
106. **No Visibility Into Abuse or Spikes**: No logging/monitoring signals when rate limits or unusual traffic spikes hit.
107. **Confusing First-30-Second Onboarding**: New users landing on a screen with no obvious first step.
108. **No Easy Way to Report Bugs or Issues**: Users having no straightforward way to report broken items, scams, or bugs.
109. **Skipping Real-Phone Smoke Tests**: Sharing a build without testing core flows on an actual mobile browser.
110. **Failing to Iterate on Real User Friction**: Never observing where real users get stuck or drop off after launch.
