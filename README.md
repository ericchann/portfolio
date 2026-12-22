# Eric Chan Photography

A static site (no build step) for GitHub Pages.

## Add photos
- **Recipes:** put one photo per recipe in `photos/recipes/`, named after the recipe's page name plus an extension, e.g. `birria-tacos.jpg`. The names are: cocktails, fun-see, kimchi-jjigae, tiramisu, sheng-jian-bao, matcha-lava-cake, sushi, beef-pepper-lunch, tteokbokki, fried-rice, vodka-pasta, castella-cake, ciabatta, dumplings, udon-noodles, creme-brulee, pizza-crust, no-knead-focaccia-bread, bolognese-sauce, japanese-milk-bread, blueberry-muffins, banana-bread, birria-tacos. `.jpg`, `.jpeg`, `.png` and `.webp` all work. Recipes without a photo show a colored tile.
- **Events:** use Pages CMS (below). Or by hand: add images to `photos/events/` and list them, in display order, in `photos/events.json`.
- Photos over 2000px on the long edge are shrunk automatically after each push to `main` (`.github/workflows/resize-photos.yml`, which runs `tools/resize-photos.py`).

## Edit photos in the browser (Pages CMS)
1. Go to https://app.pagescms.org and sign in with GitHub.
2. Install the Pages CMS GitHub App on your account and give it access to this repository.
3. Open the repository, then **Event photos**. Click the photo box to upload or pick photos, drag the thumbnails to reorder (first shows first), remove ones you don't want, and click **Save**. That commits to `main`, and the site updates in a minute or two.

Photos uploaded under **Uploads (events)** instead are added to the end of the list automatically by a GitHub Action, about a minute after upload.

The setup lives in `.pages.yml`. The **Uploads (recipes)** media library uploads to `photos/recipes/`; name each file after its recipe as described above.

## Publish
Push this folder to a GitHub repository, then in the repository go to Settings > Pages and choose "Deploy from a branch", branch `main`, folder `/ (root)`. The site appears at `https://<username>.github.io/<repository>/`. Name the repository `<username>.github.io` to get `https://<username>.github.io/` instead.

## Edit recipes
Recipe text lives in `recipes.js`.
