\name{Render}
\alias{Render}
\title{Render}
\description{Return embeddable HTML for a host application, including standard htmltools integration.}
\usage{Render (document, assets = TRUE) }
\arguments{\item{document}{Named configuration or content value; see Discover() and the package README.}
\item{assets}{TRUE includes self-contained assets; FALSE uses Assets already loaded by the host.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and componented limits.}
