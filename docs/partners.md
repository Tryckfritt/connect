# Attribute orders to your integration

[Apply for a partner code](https://tryckfritt.se/developers#earn). Include your app URL, company, intended use and expected monthly volume. Tryckfritt reviews applications manually. Check the program page for current terms.

Set the MCP URL **before starting a new session**. Replace YOUR_CODE with the URL-encoded value from Tryckfritt.

```sh
export TRYCKFRITT_MCP='https://tryckfritt.se/mcp?partner=YOUR_CODE'
python3 examples/ai-design-to-shirt/preview.py
```

Both preview examples check the `partner` field in the response to `start_session` and stop if a requested code was not applied.

| Response | Next step |
| --- | --- |
| `applied` | Keep using the returned workspace. Its order retains the attribution. |
| `not_recognised` | Check the code with support. |
| `existing_workspace` | Start a fresh session to test attribution. |

In n8n or Make, use the partner endpoint on the call that starts the session. Do not append the code to a customer's checkout URL. Avoid committing your actual configuration. For a separate test code contact [support](mailto:support@tryckfritt.se).
