# AI design to T-shirt

Run from the repository root with Python 3.10 or later.

```sh
python3 examples/ai-design-to-shirt/preview.py
python3 examples/ai-design-to-shirt/preview.py --image https://tryckfritt.se/static/tryckfritt/logo/ikon.png --size M
```

Replace the URL with a direct HTTPS link to your square artwork. The first run returns a preview and studio. The second creates a **new** design and also prepares a review link for one medium shirt. For an existing design, continue in its studio or reuse the original workspace, artwork ID and version in your backend.

The example requests 210 mm across the front. Check the returned dimensions because printable areas vary. For other aspect ratios, see [garment_guide and place_artwork](https://tryckfritt.se/developers/api#tools).
