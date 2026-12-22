# Illustrated Kumbh map: design preview

Not part of the site build and not served. Awaiting the owner's approval of the look before it becomes `/kumbh-mela-2027/map/`.

`python3 docs/design/kumbh-map/build.py /tmp/map.html` writes the standalone page (standard library only).

- `art.py` draws the scene as SVG from a fixed seed. Positions are pictorial, not to scale.
- `page.html` holds the controls and copy. Parking rows, dates and the temple closure are typed in for the preview.
  Before launch they must come from `data/` so they expire and update with the rest of the site.
