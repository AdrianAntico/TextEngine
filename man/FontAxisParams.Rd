\name{FontAxisParams}
\alias{FontAxisParams}
\title{FontAxisParams}
\description{Supply one four-character OpenType axis tag and finite value. The host provides the variable font.}
\usage{FontAxisParams (tag, value) }
\arguments{\item{tag}{Named configuration or content value; see Discover() and the package README.}
\item{value}{Exact supplied decimal text; never a numeric estimate.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
