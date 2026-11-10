\name{Export}
\alias{Export}
\title{Export}
\description{Write standalone editable HTML. Pass AssetParams to embed only the fonts that component needs.}
\usage{Export (document, path, AssetParams = NULL) }
\arguments{\item{document}{A validated TextEngine component.}
\item{path}{Output or input file path.}
\item{AssetParams}{An AssetParams record. The default loads every bundled font and format.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and componented limits.}
