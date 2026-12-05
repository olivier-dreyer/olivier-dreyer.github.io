# Olivier Dreyer — Professional Site

Lightweight static professional website using the approved Executive Journal design.

## Public pages

- `/` — senior Strategy, Operations and Transformation profile and leadership stories
- `/cv/` — online executive CV
- `/assets/Olivier-Dreyer-CV.pdf` — downloadable, text-first CV
- `/compass/` — governed AI operating-model case study

The shared stylesheet is `assets/css/site.css`. Typography uses local Georgia and Arial/Helvetica fallbacks; no web-font, client framework or application build is required. The social-sharing image is `assets/olivier-dreyer-social.png`.

## Maintain the public CV

`data/public-profile.json` is the reviewed public CV source. Update it from the approved canonical professional evidence, then run:

```sh
python -m pip install reportlab==4.4.9
python scripts/generate_public_cv.py
```

Commit the JSON, generator when changed, and both generated outputs together. The existing GitHub Actions workflow also regenerates the outputs on relevant pushes. The PDF is deterministic so unchanged inputs do not produce a new version solely because the generator ran again. Preserve email, LinkedIn and download links when changing the generator.

Before release, reconcile the homepage separately with the same factual source; the homepage is not generated from the CV JSON. Check currencies, distinct ARR milestones, employment chronology, pipeline versus booked revenue and projected versus achieved results. Preserve synthetic-data and maturity labels on Compass examples, and do not add private-project details without approval.

## Development and release

Use the existing static preview script (`serve.ps1`) or an ordinary local static server. Verify the rendered homepage, CV, Compass and 404 page at mobile, tablet and desktop widths, along with keyboard navigation and the actual PDF download. Review the generated PDF visually and confirm its extracted text and links.

GitHub Pages remains the existing deployment path and the custom domain remains `olivierdreyer.com`. No hosting migration is required.

## Recovery baseline

The version before the Executive Journal redesign is preserved at branch `baseline/pre-executive-journal-2026-12-01`, commit `f4fbfd3196e046f4c59e1fb4fa524a6a3984ad5e`. Use a reviewed revert on the production branch if recovery is needed; retain subsequent independent changes.

## Optional website analytics (configured in review branch)

The public site code in `assets/js/analytics.js` is now `olivierdreyer`, supplied by the owner. Dashboard: https://olivierdreyer.goatcounter.com/. This is a public site identifier, not a password or API token. Keep the dashboard private and review retention/processing information before release. No external analytics requests are made on previews or before a visitor opts in; browser privacy signals are respected. The integration uses GoatCounter's documented URL builder and filter, removes the raw query parameter payload, restricts the destination to the configured counter, and sends requests without a referring URL or credentials. Generic `utm_source=linkedin`, `applications` or `networking` labels are permitted as referral labels; never use person-specific tracking. Decline analytics on the owner's browsers to exclude routine visits. Report visits as estimates, event clicks rather than completed downloads, and never infer an individual recruiter identity.

Validation performed: ten simulated DOM/analytics tests passed for no consent, opt-in and query stripping, decline, saved allowance, GPC, DNT, preview hostname, unlisted path, provider filtering, and CV click/withdrawal. These are mocked logic tests, not real-browser or live service tests. Before release, verify keyboard/responsive controls, actual browser network requests (including withdrawal and blocked previews), internal navigation, and verify a consented pageview and test event in the actual private dashboard. Confirm the final privacy settings. Do not claim live tracking before deployment and dashboard receipt are verified.

The public CV generator preserves the shared analytics reference and privacy link. The latest canonical Profile must be reconciled before changing the CV content or PDF. The journal perspective is not a new software portfolio or a claim of measured AI ROI.
