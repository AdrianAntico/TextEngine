\name{Export}
\alias{Export}
\title{Export}
\description{Write standalone HTML, or one editable PowerPoint slide when format is pptx. HTML behavior is unchanged. The slide manifest records executor python.}
\usage{Export (document, path, AssetParams = NULL, format = NULL, PptxFrameParams = NULL,
    SlideExportParams = NULL) }
\arguments{\item{document}{A validated TextEngine component.}
\item{path}{Output or input file path.}
\item{AssetParams}{An AssetParams record. The default loads every bundled font and format.}
\item{format}{html or pptx. NULL selects from the file extension. html is unchanged.}
\item{PptxFrameParams}{A PptxFrameParams box in EMU. NULL on Export uses the 16:9 slide minus a half-inch margin.}
\item{SlideExportParams}{A SlideExportParams record. NULL uses picture fallback, no title or caption, and a sidecar.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
