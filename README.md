# NextCatalog
The public directory of institution references for NextLife. Records describe institutions; inclusion does not mean that an institution operates NextLife or that deployment is enabled.

- [Countries](countries.json): country codes and localized labels.
- [Türkiye](tr/tr.json): Harran University, Şanlıurfa Metropolitan Municipality, Siverek Municipality and Hacettepe University.
- [Deutschland](de/de.json): Hochschule RheinMain.
- [Installer catalog](setup-catalog.json): the public, country-aware bundle for NextSetup.

Country directories have separate files for English, Turkish, German, Arabic, Kurmanji, Spanish, Simplified Chinese and Japanese. Public institution records contain only name, description and official domain. Add new public metadata here only after reviewing it for publication. Keep deployment settings in private NextConfig and presentation assets in NextDesign. Do not add secrets, personal data, internal addresses or deployment manifests.

## Adding or customizing an institution

1. **NextCatalog:** add the public name, description and official domain below the institution's country, in all supported languages. Catalog listing alone does not enable installation.
2. **NextConfig (private):** add or update the domain configuration, the NextID authentication settings, enabled modules and service addresses. Keep credentials separately and never put internal values or data exports in this catalog.
3. **NextDesign:** add or update a presentation profile for approved artwork, colors, logos and other visible defaults. Do not put provisioning or authentication settings in a design profile.

Most institutions do not need custom module code. Configure NextID and NextRole through the authorized deployment process when a deployment needs its own sign-in or access policies. NextSetup uses the public catalog to show institution choices and does not fetch private settings from it.

## Localized module labels

The [module catalog](module-catalog.json) is English by default. [Module localization standard](modules/README.md) documents the nine translation overlays, stable identity and selected-language rendering. These are public names, not deployment claims.
