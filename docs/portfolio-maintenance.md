# Portfolio content and photo handoff

## Professional portrait

The homepage contains an explicit temporary placeholder. Replace the `portrait-placeholder` block in `_pages/about.md` with an approved, authentic photograph of Savannah. Keep the figure, provide accurate alt text, and update its caption. Prefer a well-lit portrait with room for a vertical crop. Export a web-sized image and a smaller responsive variant, include width and height, and check the crop on mobile. Do not generate a likeness. Keep the original image separately and remove private location metadata from public copies.

## Meet Savannah

The discreet footer link opens a short personal page. The professional pages remain separate. The personal page reserves an Art and makeup section for a future gallery.

Before adding the gallery, select the actual images and confirm which may be published, their captions, the intended use of the name Dahlia Vanness, and whether the page should be indexed. Use a responsive grid with meaningful alt text and a keyboard-accessible dialog with a close button, Escape handling, focus restoration, and previous and next controls. Keep originals unaltered. Add natural-history interests only as desired.

## Research

Case-study illustrations are original conceptual diagrams, except for the cropped public EZ-TV Resident View screenshot. They do not depict study results or actual interface screenshots. Add approved screenshots, thesis citations, study details, or outcomes when supplied. The existing project archive remains at /projects/archive/.

## Deployment

The repository uses Jekyll and GitHub Pages with a custom domain in CNAME. Run `bundle exec jekyll build --strict_front_matter` with the Gemfile dependencies. Verify the Pages deployment and live routes after merging changes to the publishing branch. CV and contact actions open the visitor's email application with a prefilled subject.
