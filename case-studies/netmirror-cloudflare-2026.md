# NetMirror engineering case study: Cloudflare production and reliable release checks

**Project:** [NetMirror.fit](https://netmirror.fit/)  
**Date:** December 7, 2026  
**Focus:** Cloudflare Workers, DNSSEC, production monitoring, Node.js, GitHub Actions and technical SEO

## Context

NetMirror is a legal movie, TV, anime and streaming-provider discovery website. Its goal is to help visitors find official streaming options without hosting movies or distributing unauthorized video.

The site moved its production routing onto a Cloudflare Worker. Along the way, a CI link crawler sometimes reported success while inspecting zero pages or only a small fraction of the live sitemap. That was a false positive, not a successful site audit.

## What I worked on

1. **Production architecture.** The apex domain runs through Cloudflare's proxied Worker route. It uses a reserved, non-routable originless DNS placeholder instead of a separate Vercel origin.
2. **Domain security.** Enabled Cloudflare DNSSEC signing and completed the registrar DS delegation. The connected Cloudflare dashboard subsequently reported DNSSEC **active**.
3. **Honest sitemap checks.** Replaced a partial link crawler with a bounded checker that extracts unique same-domain HTTPS URLs from the real production sitemap.
4. **Fail-closed validation.** The check rejects partial coverage, duplicate sitemap entries, 404 errors, wrong-host and wrong-path redirects, and persistent upstream failures. Temporary 502/503/504 responses receive limited retries. The checks cannot claim a pass without verifying at least 100 distinct URLs.
5. **Discovery and usability.** Retained an accessible homepage, legal streaming guides, robots and sitemap rules, and existing ad placements. Added a direct footer link to the India-first viewing-guide hub.

## Measured result

On December 7, the production GitHub Actions audit checked **106 of 106** unique sitemap URLs, and every checked route returned HTTP 200. There were **zero unresolved errors** and **zero requests requiring retry** in that run.

The automated IndexNow submission for the same 106 URLs returned HTTP 200. This is evidence of endpoint acceptance, not proof of search-engine indexing.

The technical case study and CI receipts are preserved in the **private source repository**. They are not linked here because that repository is not public. The website and its public sitemap remain independently inspectable:

- [NetMirror](https://netmirror.fit/)
- [Production sitemap](https://netmirror.fit/sitemap.xml)
- [Streaming guides](https://netmirror.fit/guides/in/where-to-watch)
- [Robots directives](https://netmirror.fit/robots.txt)

## What the numbers do not prove

A working URL is not necessarily an indexed URL. For November 7 through December 4, 2026, Google Search Console recorded **46 clicks and 1,769 impressions** for the HTTPS homepage, with an average position of 23. The homepage was indexed, but nine sampled secondary pages were still classified as `URL is unknown to Google`.

Site availability, crawl coverage, search indexing and actual search demand are separate metrics. DNSSEC also secures DNS response integrity, not application authorization or the entire hosting stack.

## December 10 production follow-up

A responsive advertising update completed a Next.js preview build and the existing Cloudflare production build. The deployed advertising script was fetched from the live site and its new placement logic verified. Movie and television details, provider directories, the homepage, news, search and the 404 template were checked in preview. One additional catalog title returned a 404; universal title availability is therefore not established. Advertising delivery and earnings were not measured by these checks.

IndexNow accepted notifications for 11 updated URLs, and the ownership key was independently verified. Google Search Console continued to report the homepage as submitted and indexed, while five sampled secondary pages remained unknown to Google. Submission acceptance is distinct from a successful recrawl or index inclusion.

The release preserved the existing domain, legal-provider destinations and consent controls. No new hosting subscription or production domain was introduced. The existing [streaming-guide hub](https://netmirror.fit/guides/in/where-to-watch) remains the primary editorial discovery entry point.

## Engineering lesson

**Build, test, document, deploy, verify.** A green badge is useful only when the tests would reliably turn red for a real defect. Coverage belongs in the contract, and successful automation should report its limitations as clearly as its results.

This is a project-focused professional note. It contains no credentials, personal history, private client details or source access instructions.
