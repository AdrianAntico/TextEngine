\name{Metric}
\alias{Metric}
\title{Metric}
\description{Present exact supplied decimal text, units, uncertainty text and source. Numeric values must be strings.}
\usage{Metric (label, value, unit = "", uncertainty = "", source = "", id = NULL, StyleParams = NULL) }
\arguments{\item{label}{Named configuration or content value; see Discover() and the package README.}
\item{value}{Exact supplied decimal text; never a numeric estimate.}
\item{unit}{Named configuration or content value; see Discover() and the package README.}
\item{uncertainty}{Named configuration or content value; see Discover() and the package README.}
\item{source}{Named configuration or content value; see Discover() and the package README.}
\item{id}{Stable content identity, generated when omitted.}
\item{StyleParams}{A StyleParams object.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and componented limits.}
