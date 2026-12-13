\name{SlideExportParams}
\alias{SlideExportParams}
\title{SlideExportParams}
\description{Choose native PowerPoint fallback, an optional renderer PNG, title, caption, alt text, and the native sidecar. values is accepted and ignored.}
\usage{SlideExportParams (fallback = "picture", picture = NULL,
    title = FALSE, caption = FALSE, alt_text = NULL, values = "display",
    sidecar = TRUE) }
\arguments{\item{fallback}{picture or refuse, for parts with no native PowerPoint object.}
\item{picture}{Path to a PNG produced by TextEngine's renderer, or NULL.}
\item{title}{Named configuration or content value; see Discover() and the package README.}
\item{caption}{Named configuration or content value; see Discover() and the package README.}
\item{alt_text}{Accessible description for the top-level slide object, or NULL for the document title.}
\item{values}{display or exact. TextEngine accepts either and writes the exact metric text.}
\item{sidecar}{TRUE embeds the native document as a custom XML part.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
