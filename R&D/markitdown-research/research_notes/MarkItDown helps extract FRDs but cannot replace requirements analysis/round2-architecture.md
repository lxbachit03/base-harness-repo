# MarkItDown (microsoft/markitdown) — Conversion architecture and PDF evidence in round two

Reviewed 2026-12-31. All versions, defaults and thresholds below refer to [v0.1.10](https://github.com/microsoft/markitdown/releases/tag/v0.1.10) at [06dd724d](https://github.com/microsoft/markitdown/commit/06dd724d5ea980f03a25de87a02f5d25c68addd3). The [guide](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#L7-L26), [package manifest](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L5-L76) and linked code were checked against the tagged checkout. This is the same revision as the [earlier PDF review](pdf-pipeline.md).

## 1. What does an installation expose to a Harness session?

### Takeaway

The core package provides a Python API and the `markitdown` command. A shell can run it on demand. MCP, the OCR plugin and the sample RTF plugin have separate packages.

### Cited Findings

- **Packages.** Core requires Python 3.10 through 3.14. The `[all]` extra groups PowerPoint, Word, Excel, PDF, Outlook, transcription and Azure dependencies. It excludes the separately packaged plugins and MCP server. The root Docker build adds FFmpeg, ExifTool and the sample plugin. [Core manifest](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L10-L76) · [Dockerfile](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/Dockerfile#L1-L34) · [RTF converter](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-sample-plugin/src/markitdown_sample_plugin/_plugin.py#L24-L70)
- **Inputs.** Python accepts local paths, binary streams, HTTP responses and HTTP(S), file or data URIs. Local paths open for binary reading. The CLI also reads standard input and takes extension, MIME type and character set hints. [API](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L351-L432) · [CLI options](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L63-L185)
- **Output.** The result carries Markdown and an optional title. The CLI can retain data URIs. It replaces the file named by `-o` using UTF-8. Standard output can replace characters unsupported by the terminal encoding. No change to agent instructions, hooks or startup reads appears in this path. [Result](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_base_converter.py#L5-L39) · [CLI output](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L309-L333)
- **Dispatch.** Magika supplements file hints. Within each candidate file type, lower priorities run first. Ties favor newer registrations. The dispatcher accepts the first result object, even with empty text. It trims trailing spaces and collapses repeated blank lines. Ordinary conversion exceptions allow another attempt. Resource limits stop dispatch. [Detection](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L805-L904) · [Order and return conditions](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L676-L803)
- **MCP.** The server depends on `markitdown[all]`. It exposes one tool, `convert_to_markdown(uri)`, returning the complete Markdown string. Standard I/O is the default. Streamable HTTP and SSE share an optional unauthenticated server bound to loopback by default. The README shows manual Claude Desktop configuration. [MCP manifest](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/pyproject.toml#L26-L40) · [Server](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/src/markitdown_mcp/__main__.py#L19-L135) · [Desktop configuration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/README.md#L57-L99)

### Inferences

- **Inference.** An on-demand local command needs no permanent tool description in the session. For a Vietnamese functional requirements document (FRD), use the Python result or a fresh UTF-8 output path. Keep the source file separate.
- **Inference.** For a trusted local client, prefer standard I/O and restrict accessible files. The server returns an entire document and has no page-range argument. Filter locally before sending long extracts to a model.

### Gaps

- The sources do not establish actual compatibility with Claude Code, Codex, OpenCode or Antigravity. Client configuration, context size and incidental dependency writes need runtime observation.

## 2. Which capabilities can involve an external service?

### Takeaway

Native PDF extraction runs locally. A local input path alone does not guarantee local processing across all formats. Archive members can trigger their own converters.

### Cited Findings

- **Format coverage.** Registered handlers include plain text, HTML, CSV, RSS, notebooks, EPUB, ZIP, PDF, DOCX, XLS/XLSX, PPTX, Outlook MSG, audio and images. URL-specific handlers cover Wikipedia, Bing results and YouTube. The guide also lists JSON and XML as text inputs. [Registration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L243-L269) · [Format list](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#L9-L26)
- **ZIP.** The converter copies each supported member to an in-memory stream and calls the same dispatcher. It silently skips unsupported formats and ordinary conversion failures. The output names the archive and converted members. [Member loop](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_zip_converter.py#L95-L137)
- **Media.** ExifTool can supply local metadata. Image and PowerPoint captioning use a configured model client. The built-in audio handler can transcribe audio from WAV, MP3, M4A or MP4 through Google. YouTube transcript retrieval calls its own API. [Metadata and captions](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_image_converter.py#L48-L81) · [Caption options](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#L349-L363) · [Audio routing](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_audio_converter.py#L78-L106) · [Speech request](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_transcribe_audio.py#L45-L64) · [YouTube](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_youtube_converter.py#L166-L206)
- **Azure.** The CLI offers mutually exclusive cloud flags. Document Intelligence submits the input bytes, supports model selection and query fields, strips HTML comments and can prepend structured fields as YAML. Content Understanding submits bytes to a compatible analyzer for documents, images, audio or video. Microsoft describes both routes as billable. [CLI](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L95-L163) · [Document Intelligence](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_doc_intel_converter.py#L451-L479) · [Content Understanding](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_cu_converter.py#L533-L570) · [Upstream comparison](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#L178-L184)

### Inferences

- **Inference.** For confidential work, restrict inputs to approved files and enforce network isolation when local processing is required. Check archive membership against emitted headings. An audio attachment can trigger remote speech recognition through recursive conversion.
- **Inference.** A successful result alone cannot prove that the desired cloud model handled a file. Verify which service actually ran before attributing quality or cost to it.

### Gaps

- Source inspection cannot quantify service charges, quality, data retention or endpoint availability. No service was contacted for a conversion in this review.

## 3. How does the native PDF path affect FRD fidelity?

### Takeaway

A form on one page can change extraction on every other page. The converter reconstructs tables from positions and provides no stable mapping from Markdown rows to source pages.

### Cited Findings

- **Requirements.** The PDF extra includes both pdfplumber and pdfminer.six. Failure to import either stops the native converter before its fallback runs. The handler excludes inputs with ZIP signatures. [Dependencies](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L55-L60) · [Imports](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L71-L87) · [Checks](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L526-L569)
- **Table reconstruction.** The active detector uses non-paragraph rows with at least three horizontal groups to infer columns. A qualifying row needs at least two column alignments. At least 20% of rows must qualify. The first row in each contiguous region becomes its header, and column widths determine space padding. [Column detection](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L144-L211) · [Row tests](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L271-L311) · [Rendering](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L335-L419)
- **Document decision.** The first pass uses pdfplumber on every page. If any page qualifies as a form, the converter joins nonempty results from that pass. Otherwise it rereads the whole document with pdfminer. Ordinary first-pass exceptions can also trigger this fallback. A final step merges standalone dot-number labels into the following nonblank line. [PDF loop](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L573-L616) · [Numbering](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L40-L68) · [Mixed and plain fixture expectations](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L1284-L1312)
- **Scans and limits.** The upstream scan test expects empty text without OCR. Default PDF limits are 128 MiB input, 100,000 glyph allocations per page, 2,000,000 across all passes and 10,000,000 output characters. These settings leave CPU, decompression and total memory outside their scope. [Scan assertion](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py#L836-L863) · [Limits](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L1-L71) · [Shared parser budget](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converter_utils/_pdf.py#L21-L43)

### Inferences

- **Inference.** Compare whole-document output with independently numbered original pages. Splitting before conversion can alter the result. Verify every continued table row, unit, exception and diagram against the source. The first data row after a page break can look like a new header.
- **Inference.** Use process time and memory limits for untrusted documents. Measure the actual padded Markdown when estimating model input.

### Gaps

- Upstream tests describe expected behavior on selected fixtures. They do not measure whether the target FRD preserves every rule, reference or visual state.

## 4. Does activating the OCR plugin prove that a scan was read?

### Takeaway

The plugin can produce page headings without sending a single image for optical character recognition (OCR). A nonempty result can therefore conceal a missing page body.

### Cited Findings

- **Configuration.** The plugin guide shows `--llm-client` and `--llm-model`. The tagged CLI parser exposes neither option. The MCP wrapper passes only plugin activation. Python accepts an explicit client, model and prompt. [Plugin guide](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/README.md#L29-L68) · [CLI parser](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L63-L185) · [MCP invocation](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/src/markitdown_mcp/__main__.py#L19-L24)
- **Priority.** The plugin registers PDF, DOCX, PPTX and XLSX handlers ahead of built-ins even when no vision service exists. Its PDF handler emits page headings and calls plain page text extraction without a service. That path differs from the native form detector despite the guide's description of fallback. [Registration](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_plugin.py#L36-L77) · [Headings](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L321-L340) · [No-service branch](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L432-L446)
- **Image handling.** With a service, the plugin sends eligible JPEGs or rendered image regions through the configured client. It orders extracted text and nonempty OCR results vertically. Ordinary model errors become empty OCR results. Full-page OCR requires the entire Markdown result to be blank. [Image selection](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L199-L235) · [Client request](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_ocr_service.py#L72-L110) · [Ordering and fallback](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/src/markitdown_ocr/_pdf_converter_with_ocr.py#L381-L474)

### Inferences

- **Inference.** Page headings alone can prevent the whole-document fallback. Test a scan with a known label, check the actual recognized text and record the selected converter. Inspect screenshots, arrows and state changes on rendered pages even if the labels survive.

### Gaps

- No model recognition accuracy, OCR latency or workflow success rate was measured here. This review inspected sources and test assertions only. It installed nothing and ran no converters or tests.
