err-helloworld
==============

*This is a trivial example plugin for [errbot](https://errbot.io/), also used for unit and integration testing of Errbot core.*


Installation
------------

### Using Errbot's `!repos install`

Execute `!repos install errbotio/err-helloworld`.

### Using `pip` (entry point package)

```bash
pip install git+https://github.com/errbotio/err-helloworld.git
```

Errbot will automatically discover the plugin via the `errbot.plugins` entry point.


Usage
-----

Execute `!help HelloWorld` to get an overview of available commands.

### Examples

```text
!hello
```


Testing & Development
---------------------

Requires Python 3.12 or newer.

1. Create a virtual environment and install the plugin with development dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install ".[dev]"
   ```

2. Run the test suite:

   ```bash
   pytest -v
   ```

3. Run linting, import sorting, and formatting checks (or install the git pre-commit hook):

   ```bash
   ruff check .
   ruff format --check .
   ```

   To run checks automatically before every commit:

   ```bash
   pre-commit install
   pre-commit run --all-files
   ```
