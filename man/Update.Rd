\name{Update}
\alias{Update}
\title{Update}
\description{Return an isolated document with one replace, before, after, remove or move operation. Replacement preserves the target identity.}
\usage{Update (document, target, content = NULL, action = "replace", before = NULL) }
\arguments{\item{document}{A validated TextEngine document.}
\item{target}{Existing stable node identity.}
\item{content}{Plain text, inline nodes or block nodes as appropriate.}
\item{action}{One of replace, before, after, remove or move.}
\item{before}{Destination identity for move.}}
\value{A typed content/configuration value, document, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and documented limits.}

