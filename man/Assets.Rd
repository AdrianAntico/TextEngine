\name{Assets}
\alias{Assets}
\title{Assets}
\description{Return trusted runtime and stylesheet HTML. AssetParams selects the font files a host loads.}
\usage{Assets (document = NULL, AssetParams = NULL) }
\arguments{\item{document}{A validated TextEngine component.}
\item{AssetParams}{An AssetParams record. The default loads every bundled font and format.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
