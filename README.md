<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/connect-dark.svg">
  <img alt="Tryckfritt Connect" src="assets/connect-light.svg" width="560">
</picture>

**Give your AI the power to print.**

Add a “Print this design” button to your app or let an AI agent turn a conversation into a custom T-shirt. You supply the artwork. Tryckfritt shows the customer a preview, takes payment, prints and ships the garment.

**Shipping within Sweden only.** No account or API key needed to try the Model Context Protocol (MCP) endpoint.

[Try the live demo](https://tryckfritt.se/developers/api#quickstart) · [API reference](https://tryckfritt.se/developers/api) · [Become a partner](https://tryckfritt.se/developers#earn)

![The Tryckfritt logo becomes a 210 mm print on a white tee, ready for the customer to review](assets/demo.gif)

## Get a preview in five minutes

In a client that supports remote MCP servers, add **Tryckfritt** using Streamable HTTP.

```text
https://tryckfritt.se/mcp
```

[Sample client configuration](examples/mcp-client/remote.json) · [Official SDK example](examples/mcp-client/)

Then ask your agent:

> Start a Tryckfritt session. Upload https://tryckfritt.se/static/tryckfritt/logo/ikon.png and put it on the front of a white Tee, centered, 210 mm wide. Show me the preview and studio links. Wait for me to choose a size.

## Run it from a terminal

Choose either example. Both use a public sample image and create a real design session. Neither submits an order or takes payment.

```sh
git clone https://github.com/tryckfritt/connect.git
cd connect

# Python 3.10+ without packages
python3 examples/ai-design-to-shirt/preview.py

# Or Node.js 20+ without packages
node examples/logo-to-workwear/preview.mjs
```

Open the **Studio** URL printed in your terminal. Change the placement or garment there. Keep each customer's workspace and links private.

## What are you building?

| Start here | What you get |
| --- | --- |
| [AI design to T-shirt · Python](examples/ai-design-to-shirt/) | A generated image on the front of a tee |
| [Logo to workwear · JavaScript](examples/logo-to-workwear/) | A 90 mm left-chest print for your logo generator |
| [MCP agent](examples/mcp-client/) | Tool discovery and a studio session |
| [Employee welcome kit](workflows/n8n/employee-onboarding/) | An HR form that prepares a welcome shirt |
| [Team apparel](workflows/n8n/team-apparel/) | One team purchase with individual size choices |
| [Chat print shop](workflows/n8n/chat-print-shop/) | An n8n agent that designs apparel in conversation |
| [Make starter](workflows/make/) | A scenario that opens a new studio |
| [Lovable or web app](docs/web-app.md) | A preview and customer checkout flow |

## How checkout works

1. Call `start_session` and keep the returned workspace for this customer.
2. Call `upload_artwork` with an image the customer has permission to print.
3. Choose product and color IDs from `list_garments`.
4. Call `place_artwork`. Show the returned preview and actual print dimensions.
5. After the customer chooses sizes, call `request_order` with the selected design version. Give them the returned `confirm_url` to review and pay.

Only the customer completes the purchase. For a design they can still edit, share the `studio_url` instead.

## Build a partner integration

Approved partners can earn commission or T-shirts on qualifying orders. [Check attribution in a new session](docs/partners.md) or [apply to the partner program](https://tryckfritt.se/developers#earn).

[Developer hub](https://tryckfritt.se/developers) · [Limits and errors](https://tryckfritt.se/developers/api#limits) · [Tryckfritt in Swedish](https://tryckfritt.se/)

## Local checks and license

Run `python3 -m unittest discover -s tests -v` with Node.js available. Tests use a local mock server.

The [MIT license](LICENSE) covers the example code and workflow templates. The Tryckfritt name, artwork and demo assets are excluded. This repository contains client integrations only.
