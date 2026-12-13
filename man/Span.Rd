\name{Span}
\alias{Span}
\title{Span}
\description{Create formatted inline text.}
\usage{Span (text, bold = FALSE, italic = FALSE, underline = FALSE, strike = FALSE,
    code = FALSE, superscript = FALSE, subscript = FALSE, StyleParams = NULL) }
\arguments{\item{text}{Named configuration or content value; see Discover() and the package README.}
\item{bold}{Named configuration or content value; see Discover() and the package README.}
\item{italic}{Named configuration or content value; see Discover() and the package README.}
\item{underline}{Named configuration or content value; see Discover() and the package README.}
\item{strike}{Named configuration or content value; see Discover() and the package README.}
\item{code}{Named configuration or content value; see Discover() and the package README.}
\item{superscript}{Named configuration or content value; see Discover() and the package README.}
\item{subscript}{Named configuration or content value; see Discover() and the package README.}
\item{StyleParams}{A StyleParams object.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
