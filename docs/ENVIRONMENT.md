# Runtime and environment guidance

Use only runtimes that are already available and permitted for your practice. The practice materials do not include credentials or a project-specific installation path.

## Check available tools

```powershell
py -3.12 --version
node --version
java -version
```

Python and Node examples use local runtimes. The optional Spark lessons require compatible Python, PySpark, and Java versions; check the official documentation for the versions available on your machine. Do not install packages solely to follow this guide.

## Optional PySpark setup

If a compatible JDK and Python interpreter are already installed, set `JAVA_HOME` and `PYSPARK_PYTHON` for the current terminal session using your local installation paths. Do not add local paths or runtime output to shared examples. The L06–L09 practice files can be run with the interpreter configured for that session.

## Optional SQL runtimes

The introductory SQL checker uses SQLite as a local bridge. MySQL examples are optional and should only be run against a database you are authorized to use. Use your own local connection settings; do not place passwords or private datasets in the repository.

## Repository exclusions

The root `.gitignore` excludes virtual environments, `.runtimes`, `.env` files, bytecode, test caches, and local output folders. Check an individual path with `git check-ignore -v <path>` before sharing a workspace snapshot.