// Node 20+. Run on a backend or from your terminal.
const endpoint = new URL(process.env.TRYCKFRITT_MCP ?? "https://tryckfritt.se/mcp");
const image = process.env.LOGO_URL || "https://tryckfritt.se/static/tryckfritt/logo/ikon.png";

async function call(name, args = {}) {
  const response = await fetch(endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      jsonrpc: "2.0", id: 1, method: "tools/call", params: { name, arguments: args },
    }),
    signal: AbortSignal.timeout(90000),
  });
  if (!response.ok) throw new Error(name + " failed with HTTP " + response.status);
  const { result, error } = await response.json();
  if (error) throw new Error(error.message);
  const text = result.content[0].text;
  if (result.isError) throw new Error(text);
  return JSON.parse(text);
}

const session = await call("start_session");
if (endpoint.searchParams.has("partner")) {
  if (session.partner !== "applied") throw new Error("Partner attribution not applied");
  console.log("Partner applied");
}
const { workspace } = session;
const { artwork_id } = await call("upload_artwork", { workspace, image_url: image });
const { garments } = await call("list_garments");
const tee = garments.find(g => g.name === "Tee");
const white = tee?.colors.find(c => c.name === "White");
if (!white) throw new Error("White Tee unavailable. Check list_garments.");
const design = await call("place_artwork", {
  workspace, artwork_id, product_id: tee.id, color_id: white.id,
  x: 0.56, y: 0.22, width: 0.15, height: 0.15, width_mm: 90,
});
console.log("Preview:", design.preview_url);
console.log("Print size (mm):", design.print_size_mm);
console.log("Studio:", session.studio_url);

const size = process.env.SHIRT_SIZE;
if (size) {
  const order = await call("request_order", {
    workspace, sizes: { [size]: 1 }, designs: [{ artwork_id, version: design.version }],
  });
  console.log("Review and pay:", order.confirm_url);
}
