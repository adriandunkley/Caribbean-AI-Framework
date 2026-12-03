# Caribbean AI Alignment local plugin

Calculate the evidence-based ratings you have assigned to a specific AI use case. The plugin returns the domain profile, a proposed 0–100 control score, evidence coverage, arithmetic bounds for missing ratings, and any unresolved critical concerns. It also includes the full Caribbean AI Alignment skill.

**Prepared by [Adrian Dunkley](https://adriandunkley.net).** Rubric and calculator: 0.1.0. Local adapter: 0.1.1. The rubric is a proposed decision aid. Field validity and reviewer agreement remain unestablished.

## What you need

Use Python 3.10 or later and a client that can launch a local stdio MCP server. The package targets [Agent Plugins 1.0.0](https://agent-plugins.org/specification) and [MCP 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle). Client support must be checked in the host you use. A hosted connector that requires an HTTPS endpoint cannot connect directly to this local process.

Download or clone this repository. Keep the entire `plugins/caribbean-ai-alignment` folder together. Its `plugin.json`, `mcp.json`, Python scripts and bundled skill are self-contained. A compatible Agent Plugins client can load that folder and expand `${PLUGIN_ROOT}` to its absolute path. No Python packages, API keys or service accounts are required.

For a client that expects its own MCP configuration, adapt this entry to the client's documented format and replace the example path with your actual absolute path:

```json
{
  "mcpServers": {
    "caribbean-ai-alignment": {
      "command": "python3",
      "args": ["-u", "/absolute/path/Caribbean-AI-Framework/plugins/caribbean-ai-alignment/scripts/mcp_server.py"]
    }
  }
}
```

On a system where the Python executable is named `python`, change only the command. The portable `mcp.json` uses the Agent Plugins schema; the example above illustrates a common client configuration and is not a claim that every host accepts that format.

## Use the two tools

Start with `explain_rubric`. It takes an empty object and returns the domain names, anchors, critical checks, formulae and interpretation limits.

Use `assess_alignment` with one argument named `assessment`. The assessment must contain `rubric_version`, `project`, `review_date`, `reviewer`, `context`, `evidence`, `ratings` and `gates`. The [worked examples](../../examples/caribbean-ai-alignment) show complete JSON inputs. The MCP tool's input schema exposes the required nested fields.

Record the country or territory, communities, languages, actual task and accountable human. Assign ratings only after reviewing the evidence. Every known domain rating and critical-check finding must cite registered evidence IDs. Use `null` for an unknown rating and `unknown` for an unchecked gate. An unsupported claim cannot become a finding simply because the JSON is valid.

The complete alignment score is withheld when any domain rating is unknown. A known-domain mean remains labelled provisional. Open critical concerns take precedence over a high score. The calculator checks the structure, references and arithmetic; the reviewer remains responsible for whether evidence is true and relevant.

## Check your installation

From the repository root, run:

```sh
python3 -m unittest discover -s tests/caribbean-ai-alignment -p 'test_mcp_transport.py' -v
```

These checks launch the actual server from an unrelated working directory, negotiate the protocol, discover both tools and calculate an assessment. They also check critical-concern precedence, malformed input, oversized messages, silent notifications and recovery within the same process. The [evaluation record](../../evaluation) distinguishes the current release run from earlier development observations. Passing these checks does not establish compatibility with every host or validate the assessment method in practice.

You can use the calculator without an MCP client:

```sh
python3 plugins/caribbean-ai-alignment/scripts/caribbean_alignment.py --rubric
python3 plugins/caribbean-ai-alignment/scripts/caribbean_alignment.py path/to/assessment.json
```

## Boundaries and troubleshooting

The server receives one UTF-8 JSON-RPC message per line and writes only protocol messages to stdout. Its declared transport is [stdio](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports). It supports `initialize`, `ping`, `tools/list`, `tools/call` and the initialization notification. It does not advertise resources, prompts, sampling, task execution or background monitoring.

A client must send `initialize`, check the returned protocol version, then send `notifications/initialized` before using the tools. If the client cannot support revision 2025-11-25, disconnect and use the CLI or a compatible client. Invalid tool inputs return a result with `isError: true`; malformed protocol requests return JSON-RPC errors, following the [MCP tools error model](https://modelcontextprotocol.io/specification/2025-11-25/server/tools).

The plugin makes no network calls, opens no arbitrary workspace files, runs no shell commands and writes no runtime files. It sees only the assessment passed to it. Evidence descriptions may contain private information; the host receiving your tool input and output still determines where those records are stored. The plugin cannot inspect your account history or confirm a deployment's behaviour on its own.

An assessment is a record for a named human decision. It is not a certification, legal opinion, national ranking or automatic permission to deploy.
