# Connect an agent

For clients that accept a remote URL under `mcpServers`, merge the entry in [remote.json](remote.json) into your settings. Other clients can use the URL directly with Streamable HTTP.

To run the official JavaScript SDK client from the repository root:

```sh
cd examples/mcp-client
npm install --no-save @modelcontextprotocol/sdk@1.32.3
node client.mjs
```

Expect a list of tools and a private studio URL. Ask the agent to call `list_garments` to see current colors and sizes. Only prepare checkout after the buyer has chosen a design and quantities.
