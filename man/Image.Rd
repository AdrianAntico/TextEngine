\name{Image}
\alias{Image}
\title{Image}
\description{Embed raster data URIs or linked HTTPS images. Linked images remain network-dependent.}
\usage{Image (src, alt, caption = "", id = NULL, StyleParams = NULL) }
\arguments{\item{src}{Named configuration or content value; see Discover() and the package README.}
\item{alt}{Named configuration or content value; see Discover() and the package README.}
\item{caption}{Named configuration or content value; see Discover() and the package README.}
\item{id}{Stable content identity, generated when omitted.}
\item{StyleParams}{A StyleParams object.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
