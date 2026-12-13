\name{Render}
\alias{Render}
\title{Render}
\description{Return embeddable HTML for a host application. The default includes every bundled font.}
\usage{Render (document, assets = TRUE, AssetParams = NULL) }
\arguments{\item{document}{A validated TextEngine component.}
\item{assets}{TRUE includes self-contained assets; FALSE uses Assets already loaded by the host.}
\item{AssetParams}{An AssetParams record. The default loads every bundled font and format.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
