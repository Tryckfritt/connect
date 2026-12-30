# Open a Tryckfritt studio from Make

Import [start-session.json](start-session.json) into a blank scenario using [Make's blueprint instructions](https://help.make.com/blueprints). Keep scheduling off. Run once and look for `workspace` and `studio_url` in the second module. Each run creates a live studio.

This starter uses HTTP v3 and JSON parsing. If your workspace asks for a data structure, let Parse JSON infer it from the first run. For manual setup, follow the [Tryckfritt Make instructions](https://tryckfritt.se/developers/api#automation). The HTTP module parses the envelope and the JSON module parses the text in the first content block.

To continue with a logo, add another HTTP POST to the same endpoint with a raw JSON body. Map the workspace from module 2.

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "upload_artwork",
    "arguments": {
      "workspace": "{{2.workspace}}",
      "image_url": "https://tryckfritt.se/static/tryckfritt/logo/ikon.png"
    }
  }
}
```

Check for an RPC error or `result.isError` before using the response in another step. Follow the [JavaScript placement example](../../examples/logo-to-workwear/preview.mjs) for the remaining calls.
