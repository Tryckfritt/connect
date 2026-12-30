# Logo to workwear

Run from the repository root with Node.js 20 or later. Each run starts a new session.

```sh
node examples/logo-to-workwear/preview.mjs
LOGO_URL=https://tryckfritt.se/static/tryckfritt/logo/ikon.png SHIRT_SIZE=L node examples/logo-to-workwear/preview.mjs
```

Use a direct logo URL and change the size to your customer's choice. Omit SHIRT_SIZE for preview only. The artwork is placed on the wearer's left chest at a requested width of 90 mm. Check transparent margins and the returned preview before offering checkout.

For a “Print this logo” action, see the [web app guide](../../docs/web-app.md).
