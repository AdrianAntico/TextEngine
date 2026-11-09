\name{Update}
\alias{Update}
\title{Update}
\description{Return an isolated component with one replace, before, after, remove or move operation. Replacement preserves the target identity.}
\usage{Update (document, target = NULL, content = NULL, action = "replace", before = NULL,
    TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL, StyleParams = NULL,
    AnimationParams = NULL) }
\arguments{\item{document}{Named configuration or content value; see Discover() and the package README.}
\item{target}{Existing stable node identity.}
\item{content}{Plain text, inline nodes or block nodes as appropriate.}
\item{action}{One of replace, before, after, remove or move.}
\item{before}{Destination identity for move.}
\item{TypographyParams}{A TypographyParams object.}
\item{EditorParams}{An EditorParams object.}
\item{ThemeParams}{A ThemeParams object.}
\item{StyleParams}{A StyleParams object.}
\item{AnimationParams}{Named configuration or content value; see Discover() and the package README.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and componented limits.}
