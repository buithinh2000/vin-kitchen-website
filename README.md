# VK Kitchen website

A static cabinetry-only marketing website for Bendigo, Echuca–Moama and Shepparton.

## Contact
Phone: 0434 975 766
Email: vinkitchencab@gmail.com

## Enquiries
Because FormSubmit submitted requests were not delivered to the business inbox, it is **disabled** until separately verified. The form now opens a Gmail web compose draft, prefilled with visitor information. Visitors have to click Send in Gmail; the website itself does not submit or store personal information. Alternative actions:
- **Open Gmail** web compose directly, no native mail app required
- **Copy Email Address** via clipboard with a fallback for older browsers
- Visible, selectable text email address
- Click-to-call phone number

Do not reintroduce mailto/native email app links or automatic form claims until a verified form solution is configured.

## Images
The 4 distinct service images are locked by `scripts/check_service_images.py`, retained unchanged in this update.

## Preview
https://vkkitchen.cabinetosai.com/

Custom domain `vkkitchen.cabinetosai.com` is active on GitHub Pages with HTTPS enforced due to Cloudflare auth issues. No DNS was modified.

## VK Kitchen rebrand (29 Nov 2026)
Public brand has been renamed **VK KITCHEN — CABINETRY** using a charcoal, white and natural timber palette. Phone/email stay unchanged. Requested new custom domain `vkkitchen.cabinetosai.com` is **pending**, because Cloudflare DNS connector returned error 9106 and did not create the CNAME. New hostname `vkkitchen.cabinetosai.com` is configured on GitHub Pages to keep the site online. Do not switch the GitHub Pages CNAME until the new DNS record is confirmed.

## Brand final — VK Kitchen Cabinetry
The confirmed identity is **VK KITCHEN — CABINETRY**, with charcoal V and timber K on white, matching the owner's VK Kitchen signage reference. Logo is a scalable SVG vector adaptation of the approved sign in `assets/vk-kitchen-logo.svg`. Favicon: `assets/vk-favicon.svg`. Do not reintroduce a VIN Kitchen header, old theme logo or branded email subject. The existing contact email `vinkitchencab@gmail.com` is intentional until the owner changes email accounts. Run `python3 scripts/check_vk_brand.py` before publishing.
