# The Windows Store python3 alias must never be selected.
library(TextEngine)
checks <- 0L
check <- function(x) { stopifnot(isTRUE(x)); checks <<- checks + 1L }
message_of <- function(expr) tryCatch(force(expr), error = function(e) conditionMessage(e))
is_windowsapps <- getFromNamespace(".te_is_windowsapps", "TextEngine")
resolve <- getFromNamespace(".te_python", "TextEngine")

old_python <- Sys.getenv("TEXTENGINE_PYTHON", "")
old_path <- Sys.getenv("PATH", "")
on.exit({
  Sys.setenv(TEXTENGINE_PYTHON = old_python)
  Sys.setenv(PATH = old_path)
}, add = TRUE)

check(isTRUE(is_windowsapps("C:/Users/x/AppData/Local/Microsoft/WindowsApps/python3.exe")))
check(isTRUE(is_windowsapps("C:\\Users\\x\\AppData\\Local\\Microsoft\\WindowsApps\\python3.exe")))
check(!isTRUE(is_windowsapps("C:/Python312/python.exe")))
check(!isTRUE(is_windowsapps("-3")))

real <- resolve("resolver-setup")
check(!is_windowsapps(real))
check(file.exists(real))

root <- tempfile("textengine-python-resolver-")
dir.create(root, recursive = TRUE, showWarnings = FALSE)
marker <- file.path(root, "marker.txt")
stub_dir <- file.path(root, "WindowsApps")
bad_dir <- file.path(root, "bad")
dir.create(stub_dir, recursive = TRUE, showWarnings = FALSE)
dir.create(bad_dir, recursive = TRUE, showWarnings = FALSE)
write_stub <- function(dir, name) {
  if (.Platform$OS.type == "windows") {
    path <- file.path(dir, paste0(name, ".cmd"))
    writeLines(c("@echo off", paste0("echo ran>\"", marker, "\""), "exit /b 0"), path)
  } else {
    path <- file.path(dir, name)
    writeLines(c("#!/bin/sh", paste0("echo ran > \"", marker, "\""), "exit 0"), path)
    Sys.chmod(path, "0755")
  }
  path
}
write_failing <- function(dir, name) {
  if (.Platform$OS.type == "windows") {
    path <- file.path(dir, paste0(name, ".cmd"))
    writeLines(c("@echo off", "exit /b 1"), path)
  } else {
    path <- file.path(dir, name)
    writeLines(c("#!/bin/sh", "exit 1"), path)
    Sys.chmod(path, "0755")
  }
  invisible(path)
}
for (name in c("python", "python3", "py")) write_stub(stub_dir, name)
write_failing(bad_dir, "python")
stub_python <- if (.Platform$OS.type == "windows") file.path(stub_dir, "python.cmd") else file.path(stub_dir, "python")

missing <- file.path(root, "missing-python")
Sys.setenv(TEXTENGINE_PYTHON = missing)
missed <- message_of(resolve("missing"))
check(is.character(missed) && grepl("TEXTENGINE_PYTHON", missed, fixed = TRUE))
check(!file.exists(marker))

Sys.setenv(TEXTENGINE_PYTHON = normalizePath(stub_python, winslash = "/", mustWork = TRUE))
Sys.setenv(PATH = paste(dirname(real), old_path, sep = .Platform$path.sep))
refused <- message_of(resolve("store-alias"))
check(is.character(refused) && grepl("TEXTENGINE_PYTHON", refused, fixed = TRUE))
check(!file.exists(marker))

Sys.setenv(TEXTENGINE_PYTHON = real)
chosen <- resolve("configured")
check(identical(normalizePath(chosen, winslash = "/", mustWork = TRUE), normalizePath(real, winslash = "/", mustWork = TRUE)))
check(!file.exists(marker))

Sys.setenv(TEXTENGINE_PYTHON = "")
Sys.setenv(PATH = paste(c(stub_dir, bad_dir, dirname(real)), collapse = .Platform$path.sep))
found <- resolve("path-search")
check(identical(normalizePath(found, winslash = "/", mustWork = TRUE), normalizePath(real, winslash = "/", mustWork = TRUE)))
check(!is_windowsapps(found))
check(!file.exists(marker))

Sys.setenv(PATH = stub_dir)
nowhere <- message_of(resolve("nowhere"))
check(is.character(nowhere) && grepl("TEXTENGINE_PYTHON", nowhere, fixed = TRUE))
check(!file.exists(marker))

python_env <- getFromNamespace(".te_python_env", "TextEngine")
if (.Platform$OS.type == "windows") {
  check(is.null(python_env(real)))
} else {
  env <- python_env(real)
  lib <- normalizePath(file.path(dirname(dirname(real)), "lib"), winslash = "/", mustWork = FALSE)
  check(is.character(env) && any(grepl("=", env, fixed = TRUE)))
  if (dir.exists(lib)) {
    line <- env[grepl("^LD_LIBRARY_PATH=", env)]
    value <- sub("^LD_LIBRARY_PATH=", "", line)
    parts <- strsplit(value, ":", fixed = TRUE)[[1L]]
    check(length(line) == 1L && identical(parts[[1L]], lib) && sum(parts == lib) == 1L)
  }
}

cat("R python resolver checks:", checks, "\n")
