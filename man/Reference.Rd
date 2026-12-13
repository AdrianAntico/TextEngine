\name{Reference}
\alias{Reference}
\title{Reference}
\description{Create an explicit reference, safe URL and supplied text.}
\usage{Reference (label, content, href, id = NULL, StyleParams = NULL) }
\arguments{\item{label}{Named configuration or content value; see Discover() and the package README.}
\item{content}{Plain text, inline nodes or block nodes as appropriate.}
\item{href}{Named configuration or content value; see Discover() and the package README.}
\item{id}{Stable content identity, generated when omitted.}
\item{StyleParams}{A StyleParams object.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
