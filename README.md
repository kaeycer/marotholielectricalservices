# Marotholi Electrical Services website

Static site. Deploys to Vercel as-is (vercel.json turns /areas into areas.html).

## Change the domain (do this once the domain is bought)
1. Open build.py and change the SITE line near the top, e.g.
   SITE = "https://www.marotholielectrical.co.za"
2. Run:  python3 build.py
   This rewrites every page, sitemap.xml, robots.txt and llms.txt with the new domain.

Phone, email and WhatsApp number are in the same settings block.

## Pages
/  /electrical-services  /solar-installation  /backup-power  /solar-geysers  /solar-maintenance  /areas

## Customer tools (tools.js)
- /quote: quote builder. Writes a WhatsApp or email message; nothing is stored or sent by the site. /quote?job=Solar%20geysers preselects a job.
- /backup-power#calculator: rough inverter and battery size from typical appliance figures, sendable on WhatsApp.
- Phone action bar (Call / WhatsApp / Get a quote) on every page.
- Vercel Web Analytics: turn on in the Vercel project (Analytics tab).
