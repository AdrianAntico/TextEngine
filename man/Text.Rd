\name{Text}
\alias{Text}
\title{Text}
\description{Build a validated document from typed blocks and matching Params objects.}
\usage{Text (..., title = "Untitled", id = NULL, TypographyParams = NULL, EditorParams = NULL, 
    ThemeParams = NULL) }
\arguments{\item{...}{Typed content blocks.}
\item{title}{Named configuration or content value; see Discover() and the package README.}
\item{id}{Stable content identity, generated when omitted.}
\item{TypographyParams}{A TypographyParams object.}
\item{EditorParams}{An EditorParams object.}
\item{ThemeParams}{A ThemeParams object.}}
\value{A typed content/configuration value, document, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and documented limits.}

