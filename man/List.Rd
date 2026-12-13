\name{List}
\alias{List}
\title{List}
\description{Create bullet or ordered items from strings or sequences of blocks.}
\usage{List (items, ordered = FALSE, start = 1L, type = NULL,
    id = NULL, StyleParams = NULL) }
\arguments{\item{items}{Named configuration or content value; see Discover() and the package README.}
\item{ordered}{Named configuration or content value; see Discover() and the package README.}
\item{start}{Named configuration or content value; see Discover() and the package README.}
\item{type}{Ordered-list marker: NULL, 1, a, A, i or I. Bullet lists refuse numbering.}
\item{id}{Stable content identity, generated when omitted.}
\item{StyleParams}{A StyleParams object.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
