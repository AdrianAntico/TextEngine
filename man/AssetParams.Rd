\name{AssetParams}
\alias{AssetParams}
\title{AssetParams}
\description{Choose full, document, or none for bundled font files, and all or woff2 for font formats.}
\usage{AssetParams (fonts = "full", formats = "all") }
\arguments{\item{fonts}{full, document, or none.}
\item{formats}{all keeps woff2, woff, and truetype; woff2 keeps the modern file only.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
