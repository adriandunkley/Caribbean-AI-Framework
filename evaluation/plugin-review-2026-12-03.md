# Local plugin review — 3 December 2026

## Result and scope

The reviewed adapter is `plugins/caribbean-ai-alignment/scripts/mcp_server.py`, version 0.1.1, targeting MCP 2025-11-25. The review inspected source and exercised real stdio subprocesses, including a standalone plugin copy. All 13 transport tests passed after the fixes below. The complete release runner subsequently passed 35 tests: 22 scorer tests and 13 transport tests. See [current-verification.json](current-verification.json) and [test-output.txt](test-output.txt) for the recorded release run.

The canonical scorer, its two bundled copies, and the bundled skill were not changed. All three scorer files retained SHA-256 `008864e770de3b67e850e8ac4c96e2b63c946d1ce254d6a113a92f7317e019f8`.

## Findings and changes

| Finding reproduced before the fix | Change and regression evidence |
| --- | --- |
| A `ping` with a 5,000-digit integer ID raised an uncaught decoder `ValueError` on Python 3.12. The process exited with code 1 and did not answer the next valid request. | The decoder now catches its supported numeric-range errors. `test_integer_conversion_limit_does_not_terminate_session` confirms recovery in the same process. |
| A `ping` with the escaped ID `"\ud800"` raised `UnicodeEncodeError` while emitting its reply. The process exited with code 1. | Responses use JSON escapes, preserving the ID while keeping the wire bytes valid UTF-8. `test_escaped_unicode_id_preserves_response_and_session` also checks a normal Unicode ID and a subsequent ping. |
| Parse errors and invalid IDs produced `id: null`, outside the declared revision's optional string/integer error-ID definition. | Errors without a readable ID now omit it. Strengthened malformed-input and oversized-input assertions verify omission; identified protocol errors retain their request IDs. See the MCP base protocol and its linked source schema below. |
| Launching a clean plugin copy generated `scripts/__pycache__/caribbean_alignment.cpython-312.pyc`, conflicting with its stated no-write behavior. | The adapter disables bytecode generation before importing the scorer. The standalone regression compares all package files before and after launch. |
| The standalone plugin directory did not include the repository's MIT license notice. | An unchanged copy of the root `LICENSE` now accompanies the plugin. |

The roundtrip test previously used the bundled scorer as its expected-value source. It now loads the canonical scorer independently. A separate test compares both bundled scorer files with the canonical source byte for byte.

The standalone test copies only the plugin directory into a temporary path containing spaces, expands its actual `mcp.json`, removes inherited `PYTHONPATH` and `PYTHONDONTWRITEBYTECODE`, and runs a constructed assessment. It verifies the canonical result and unchanged package files. This is a local configuration-launch check, not an installation in an Agent Plugins host.

## Reproduce the transport verification

From the repository root:

```sh
python3 -m unittest discover -s tests/caribbean-ai-alignment -p 'test_mcp_transport.py' -v
```

The review's final transport-only run returned exit code 0: `Ran 13 tests in 0.623s`, `OK`. Every subprocess checked by the suite exited cleanly with empty stderr. The original nine checks remain, with four additional tests and stronger assertions. These results describe this recovered release; they do not replace the historical 31-test development record.

## Limited SDK interoperability observation

A live `ClientSession` using the separately installed MCP Python SDK 1.29.0 negotiated revision 2025-11-25, discovered `assess_alignment` and `explain_rubric`, and received eight rubric domains with `isError: false`. The pipes remained open during the exchange, so this also checked that replies arrived before stdin reached EOF.

Reproduce that optional check with [tools/smoke_mcp_sdk.py](../tools/smoke_mcp_sdk.py):

```sh
python3 tools/smoke_mcp_sdk.py
```

The script requires an already installed `mcp` package. It does not install packages and is not part of the standard-library CI suite. The SDK version is reported in its output; a different installed version is a different interoperability observation.

SDK 1.29.0's error-response model rejected both null and omitted IDs when inspected separately, while the official target schema permits omission. The successful smoke check therefore establishes only initialization, discovery and a rubric call. It does not establish error-path conformance, support in every MCP client, or execution inside native Claude, Gemini or ChatGPT. None of these checks validates the truth of supplied evidence, reviewer agreement or field outcomes.

## Primary protocol and package references

Inspected on 3 December 2026:

- [MCP 2025-11-25 base protocol](https://modelcontextprotocol.io/specification/2025-11-25/basic): request IDs, error responses and JSON Schema conventions; the page links the normative TypeScript schema.
- [MCP 2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle): initialization notification and protocol-version negotiation.
- [MCP 2025-11-25 transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports): UTF-8, newline-delimited stdio messages and protocol-only stdout.
- [MCP 2025-11-25 tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools): tool definitions and the distinction between protocol errors and tool execution errors.
- [Agent Plugins 1.0.0 specification](https://agent-plugins.org/specification): standalone package layout, subprocess launch and placeholder expansion.
- [Agent Plugins 1.0.0 manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) and [MCP configuration schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json): the reviewed configuration fields and declared schema identifiers.
