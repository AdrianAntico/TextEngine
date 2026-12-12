library(TextEngine)
root <- commandArgs(trailingOnly=TRUE)[1]
dir.create(file.path(root,"man"),showWarnings=FALSE)
descriptions <- list(
  Text="Build one embeddable text component from strings, rich inline content or typed blocks.",
  Break="Create a native inline hard break.", Rule="Create a native horizontal rule with stable identity and typed styling.",
  Paragraph="Create plain or rich inline prose.", Heading="Create a level-one through level-six heading with a stable identity.",
  Span="Create formatted inline text.", Link="Create a safe HTTP, HTTPS, mailto or fragment link.",
  List="Create bullet or ordered items from strings or sequences of blocks.", Quote="Create a block quotation.",
  Equation="Typeset supplied LaTeX with bundled KaTeX. No scientific calculation is performed.",
  Code="Create highlighted code in plaintext, python, r, javascript, json, sql or bash.",
  Metric="Present exact supplied decimal text, units, uncertainty text and source. Numeric values must be strings.",
  Citation="Link a caller-labelled citation to an existing stable content identity.",
  Reference="Create an explicit reference, safe URL and supplied text.", Footnote="Create a caller-labelled footnote.",
  Disclosure="Create a native expandable section, preserving its open state.",
  Image="Embed raster data URIs or linked HTTPS images. Linked images remain network-dependent.",
  StyleParams="Configure visibility, alignment, colors, font size and tooltip.", TypographyParams="Configure component typography, responsive sizing and variable-font axes.",
  EditorParams="Configure direct editing, toolbar and local property-inspector visibility.", ThemeParams="Configure paper or ink mode and accent color.",
  AssetParams="Choose full, document, or none for bundled font files, and all or woff2 for font formats.",
  Assets="Return trusted runtime and stylesheet HTML. AssetParams selects the font files a host loads.",
  Render="Return embeddable HTML for a host application. The default includes every bundled font.",
  AnimationParams="Configure native fade, rise or reveal animation. Reduced-motion preference is always respected.",
  FontAxisParams="Supply one four-character OpenType axis tag and finite value. The host provides the variable font.",
  Update="Return an isolated component with one replace, before, after, remove or move operation. Replacement preserves the target identity.",
  Inspect="Return retained structured content and node identities. Does not capture an open browser.",
  Discover="Return actual public signatures for humans and agents.", Save="Validate and save structured JSON. Capture browser edits with browser Save first.",
  Open="Restore a validated component from a file path or decoded browser state.",
  Export="Write standalone HTML, or one editable PowerPoint slide when format is pptx. HTML behavior is unchanged. The slide manifest records executor python.",
  PptxFrameParams="Integer EMU box for a slide component. Left and top are zero or positive. Width and height are greater than zero.",
  SlideExportParams="Choose native PowerPoint fallback, an optional renderer PNG, title, caption, alt text, and the native sidecar. values is accepted and ignored.",
  SlideTargetParams="Existing pptx path and zero-based slide index used by AddToSlide.",
  AddToSlide="Add one component to an existing slide by calling the installed Python writer. The manifest executor is python."
)
for(n in names(descriptions)) {
  fn <- getExportedValue("TextEngine",n)
  usage <- paste(deparse(args(fn),width.cutoff=78L),collapse="\n")
  usage <- sub("^function",n,usage)
  usage <- sub("\nNULL$","",usage)
  keys <- names(formals(fn))
  arguments <- paste(vapply(keys,function(k) paste0("\\item{",k,"}{",switch(k,
    "..."="Typed content blocks.",
    "content"="Plain text, inline nodes or block nodes as appropriate.",
    "id"="Stable content identity, generated when omitted.",
    "target"="Existing stable node identity.",
    "value"="Exact supplied decimal text; never a numeric estimate.",
    "StyleParams"="A StyleParams object.",
    "TypographyParams"="A TypographyParams object.",
    "EditorParams"="An EditorParams object.",
    "ThemeParams"="A ThemeParams object.",
    "component"="A validated TextEngine component.",
    "path"="Output or input file path.",
    "source"="A JSON file path or decoded current component value.",
    "assets"="TRUE includes self-contained assets; FALSE uses Assets already loaded by the host.",
    "document"="A validated TextEngine component.",
    "AssetParams"="An AssetParams record. The default loads every bundled font and format.",
    "format"="html or pptx. NULL selects from the file extension. html is unchanged.",
    "PptxFrameParams"="A PptxFrameParams box in EMU. NULL on Export uses the 16:9 slide minus a half-inch margin.",
    "SlideExportParams"="A SlideExportParams record. NULL uses picture fallback, no title or caption, and a sidecar.",
    "slide"="A SlideTargetParams naming an existing pptx file and zero-based slide index.",
    "left"="Left edge in EMU. An integer, zero or positive.",
    "top"="Top edge in EMU. An integer, zero or positive.",
    "width"="Width in EMU. An integer greater than zero.",
    "height"="Height in EMU. An integer greater than zero.",
    "fallback"="picture or refuse, for parts with no native PowerPoint object.",
    "picture"="Path to a PNG produced by TextEngine's renderer, or NULL.",
    "alt_text"="Accessible description for the top-level slide object, or NULL for the document title.",
    "values"="display or exact. TextEngine accepts either and writes the exact metric text.",
    "sidecar"="TRUE embeds the native document as a custom XML part.",
    "index"="Zero-based slide index.",
    "fonts"="full, document, or none.",
    "formats"="all keeps woff2, woff, and truetype; woff2 keeps the modern file only.",
    "type"="Ordered-list marker: NULL, 1, a, A, i or I. Bullet lists refuse numbering.",
    "action"="One of replace, before, after, remove or move.",
    "before"="Destination identity for move.",
    "Named configuration or content value; see Discover() and the package README."),"}"),character(1)),collapse="\n")
  text <- paste0("\\name{",n,"}\n\\alias{",n,"}\n\\title{",n,"}\n\\description{",descriptions[[n]],"}\n\\usage{",usage,"}\n\\arguments{",arguments,"}\n\\value{A typed content/configuration value, component, inspection result or file path, as described.}\n\\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and componented limits.}\n")
  lines <- strsplit(text,"\n",fixed=TRUE)[[1]]
  lines <- sub("[[:blank:]]+$","",lines)
  while(length(lines) && !nzchar(tail(lines,1L))) lines <- head(lines,-1L)
  writeLines(lines,file.path(root,"man",paste0(n,".Rd")),useBytes=TRUE)
}
