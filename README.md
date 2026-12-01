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
