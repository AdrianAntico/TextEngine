\name{AddToSlide}
\alias{AddToSlide}
\title{AddToSlide}
\description{Add one component to an existing slide by calling the installed Python writer. The manifest executor is python.}
\usage{AddToSlide (document, slide, PptxFrameParams, SlideExportParams = NULL) }
\arguments{\item{document}{A validated TextEngine component.}
\item{slide}{A SlideTargetParams naming an existing pptx file and zero-based slide index.}
\item{PptxFrameParams}{A PptxFrameParams box in EMU. NULL on Export uses the 16:9 slide minus a half-inch margin.}
\item{SlideExportParams}{A SlideExportParams record. NULL uses picture fallback, no title or caption, and a sidecar.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
