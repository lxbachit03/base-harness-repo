# MarkItDown (microsoft/markitdown) optional formats, plugins and local MCP

Read and ran on 2026-12-31 (UTC+7) at [v0.1.10, 06dd724](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3). All figures below are local observations from this date unless attributed to upstream. The trial used Windows, Python 3.14.7, MarkItDown 0.1.10, markitdown-ocr 0.1.3, markitdown-sample-plugin 0.1.0a1, markitdown-mcp 0.0.1a9 and mcp 2.4.1. Python package metadata supplied the versions. No FRD entered these checks.

## 1. Which inputs yielded useful content locally?

### Takeaway

The local converters returned recognizable text and structure from each Office and text fixture. JPEG conversion returned an empty string twice. An application should check the output before relying on conversion success.

### Cited Findings

The [upstream fixtures](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_files) supplied the named files. For each row run `md.convert_local(path).markdown` with `md = MarkItDown(enable_plugins=False)`. The last row uses a generated ZIP containing `hello.txt` with `Hello Feature 27` and `sku.csv` with header `id,name` and row `27,Feature`. Each row ran. Times use Python `perf_counter` around a single call in one process, excluding imports and constructor. Length means Python characters.

| Input | ms | Characters | Observed content |
| --- | ---: | ---: | --- |
| test.docx | 111.14 | 4,651 | Paper title and authors |
| test.pptx | 52.26 | 2,047 | Slide marker and title |
| test.xlsx | 35.94 | 808 | Sheet heading and table |
| test.xls | 39.04 | 808 | Same initial headings and rows |
| test_outlook_msg.msg | 12.95 | 173 | Sender, recipient and subject |
| test.epub | 18.77 | 485 | Book metadata |
| test_mskanji.csv | 226.71 | 93 | Japanese table headers and three data rows |
| test.json | 12.16 | 229 | Formatted keys, values and array |
| test_blog.html | 189.50 | 10,743 | Navigation links still present |
| test_rss.xml | 136.18 | 211,873 | Feed and article headings |
| test_notebook.ipynb | 10.63 | 123 | Headings and fenced Python cells |
| test.jpg | 9.90 and 5.08 | 0 both times | Ran, no usable text |
| test_wikipedia.html | 357.34 | 192,164 | Menu and page navigation |
| test_serp.html | 291.72 | 70,922 | Page links and navigation |
| demo.zip | 20.28 | 139 | Separate file headings, text and CSV table |

- **Ran with origin metadata.** Added `stream_info=StreamInfo(url=url, charset="utf-8")` to the two local HTML snapshots using the [fixture URLs](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/_test_vectors.py#L202-L224). Wikipedia began with the article title (156,481 characters, 318.53 ms). Bing began with search results (12,244 characters, 56.30 ms). These calls read local bytes.
- **Ran input methods.** `md.convert_stream(io.BytesIO(b'Hello Feature 27'))` returned the original text in 4.51 ms. `md.convert_uri('data:text/html,%3Ch1%3EFeature%2027%3C%2Fh1%3E')` returned `# Feature 27` in 5.07 ms. A temporary HTTP responder on 127.0.0.1 served only the same HTML. Both `md.convert_uri(url)` and `md.convert_response(requests.get(url, timeout=3))` returned that heading in 10.10 and 7.26 ms respectively. The responder stopped after the calls.
- **Image limitation.** `Get-Command exiftool` found no executable. No vision client was configured. The [image converter](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_image_converter.py) builds output from selected metadata and optional captions.

### Inferences

- Check for empty or irrelevant text. Use accurate origin metadata for saved web pages. A shorter output alone cannot prove that relevant information survived.

### Gaps

- No field-by-field accuracy comparison across formats. The timings describe individual calls on this machine.
- **Not run** under the local-only scope were remote HTTPS retrieval, YouTube transcripts, [Google speech recognition](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_transcribe_audio.py), image captioning and the [Azure services](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md). Document Intelligence models, query fields and add-ons, Content Understanding analyzers, structured extraction and video need approved endpoints and credentials. No separate EXIF extraction ran without ExifTool.

## 2. What changes when plugins and MCP are enabled?

### Takeaway

The sample plugin extracted RTF text. Enabling the OCR plugin without a vision client left the tested Office outputs unchanged. Standard input/output, Streamable HTTP and server-sent events (SSE) exposed one conversion tool apiece.

### Cited Findings

- **Ran plugin discovery.** `python -m markitdown --list-plugins` listed `ocr` and `sample_plugin` in 1,771.50 ms. `python -m markitdown --use-plugins demo.rtf` returned `Hello Feature 27` in 1,823.22 ms. Both exited 0. CLI times include process startup. The [sample](https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-sample-plugin) input was generated as `{\rtf1\ansi Hello \b Feature\b0  27}`. Without plugins, `convert_local` retained the RTF markup (16.27 ms). With plugins, it returned the clean text (5.49 ms).
- **Ran OCR fallback.** Compared `.markdown` with plugins off and on. Enabled calls plus equality checks took 106.63 ms for DOCX, 46.90 ms for PPTX and 37.90 ms for XLSX. All strings matched. [Registration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_plugin.py) creates an OCR service only if both client and model are provided.
- **Ran stdio.** Spawned `python -m markitdown_mcp` with `MARKITDOWN_ENABLE_PLUGINS=true` for each [handshake](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/tests/test_stdio_protocols.py). Sent `tools/list` and called `convert_to_markdown` on the RTF file URI and the HTML data URI. Both returned the expected strings and `isError=false`. Elapsed time from launch through both responses was 2.379 s for `initialize` (2025-06-18) and 2.646 s for `server/discover` (2026-07-28).
- **Ran loopback transports.** `python -m markitdown_mcp --http --host 127.0.0.1 --port 51576` took 2.451 s to accept a socket connection. On this one process the [HTTP and SSE exchanges](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/tests/test_http_transports.py) each initialized, listed the tool and returned `# Feature 27` from the HTML data URI. HTTP POST to `/mcp` took 58 ms for the sequence. SSE GET on `/sse` with POST to its returned endpoint took 39 ms. Each server process was terminated after use.

### Inferences

- For one local file, prefer `convert_local` with controlled paths or `convert_stream` with supplied bytes. The [MCP implementation](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/src/markitdown_mcp/__main__.py) delegates URI access to the server process. Keep any pilot restricted to trusted clients and limited file access.

### Gaps

- **Not run in this check** were actual vision OCR, Docker builds, desktop host registration or public interfaces. These need a configured vision service, container setup, host changes or network exposure outside this local trial. Protocol success alone does not establish compatibility with a particular desktop client.
