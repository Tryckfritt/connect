# Add a print button to Lovable or another web app

Start with the [JavaScript example](../examples/logo-to-workwear/preview.mjs). Move its HTTP helper into a backend action. Keep the MCP endpoint in server configuration. The following prompt describes the two actions for a Lovable project.

> Add a “Print on a shirt” button next to each saved design. Show delivery within Sweden before the user starts. When clicked, send the design ID to a server function. Check ownership and get a direct image URL from our storage. Start a Tryckfritt workspace, upload the image, list garments and place the artwork on a white Tee. Show the preview, actual dimensions and an “Edit in studio” link. Keep the workspace, artwork ID and version in a record owned by the signed-in user. Ask for size and quantity before enabling “Review and pay”.

For the checkout action, validate the size against the current catalog and require a positive integer quantity. Load the saved design for this user, then call:

```js
const order = await call("request_order", {
  workspace, designs: [{ artwork_id, version }], sizes: { [size]: quantity }
});
return { checkoutUrl: order.confirm_url };
```

If the buyer edits in the studio, let them finish there or refresh the approved version before checkout. A link does not prove payment. Use [order_status](https://tryckfritt.se/developers/api#tools) when you have an order reference.

Avoid logging artwork, private URLs or customer information. Show a retry option on transient errors and respect [rate limits](https://tryckfritt.se/developers/api#limits). Avoid automatic retries of calls that create new sessions or orders.
