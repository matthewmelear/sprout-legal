# sprout-legal

Public legal docs for the Sprout apps (Sketchy, Polya, Hero) — hosted on GitHub Pages so each app's App Store and Play Store listing can link to them.

## Live URLs

- https://matthewmelear.github.io/sprout-legal/
- Sketchy:
  - https://matthewmelear.github.io/sprout-legal/sketchy/privacy
  - https://matthewmelear.github.io/sprout-legal/sketchy/terms

## Where the source lives

The markdown sources of truth live in each app's repo (e.g.
`../sketchy/legal/privacy.md`). This repo only stores the **rendered HTML**
plus a small build script.

## Updating

After editing an app's markdown:

```sh
pip3 install --user markdown   # one-time
./build.py
git commit -am "Update legal docs"
git push
```

GH Pages picks up the change within a minute or two.
