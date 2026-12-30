// Tryckfritt with the official MCP TypeScript SDK.
// Works in plain Node 20+ as an ES module.
//
//   npm install --no-save @modelcontextprotocol/sdk@1.32.3
//   node client.mjs

import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport }
  from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const url = new URL(process.env.TRYCKFRITT_MCP ?? "https://tryckfritt.se/mcp");
const client = new Client({ name: "tryckfritt-connect", version: "1.0.0" });
try {
  await client.connect(new StreamableHTTPClientTransport(url));
  const { tools } = await client.listTools();
  console.log(tools.length, "tools:", tools.map(t => t.name).join(", "));
  const result = await client.callTool({ name: "start_session", arguments: {} });
  if (result.isError) throw new Error(result.content[0].text);
  const session = JSON.parse(result.content[0].text);
  if (url.searchParams.has("partner") && session.partner !== "applied") {
    throw new Error("Partner attribution not applied");
  }
  console.log("Studio:", session.studio_url);
} finally {
  await client.close();
}
