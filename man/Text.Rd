\name{Text}
\alias{Text}
\title{Text}
\description{Build one embeddable text component from strings, rich inline content or typed blocks.}
\usage{Text (..., title = "Text component", id = NULL,
    TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL,
    StyleParams = NULL, AnimationParams = NULL) }
\arguments{\item{...}{Typed content blocks.}
\item{title}{Named configuration or content value; see Discover() and the package README.}
\item{id}{Stable content identity, generated when omitted.}
\item{TypographyParams}{A TypographyParams object.}
\item{EditorParams}{An EditorParams object.}
\item{ThemeParams}{A ThemeParams object.}
\item{StyleParams}{A StyleParams object.}
\item{AnimationParams}{Named configuration or content value; see Discover() and the package README.}}
\value{A typed content/configuration value, component, inspection result or file path, as described.}
\details{TextEngine validates structural content and supplied values. It performs no estimation. See the package README for executable examples and the documented limits.}
