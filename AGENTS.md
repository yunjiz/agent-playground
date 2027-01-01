# Rules for agents

This repo holds many small, independent projects, one folder each: `projects/<name>/`.

- For a new project, create `projects/<name>/`. Use a short name with lowercase letters, digits and `-`.
- For an existing project, change only its own folder. Never change other projects.
- Every project needs:
  - `README.md`: what it does and how to run it
  - `tests/`: tests that check the real behaviour, including mistakes and edge cases
  - Python: `requirements.txt` (it may be empty). Tests run with pytest from the project folder.
  - Go: `go.mod`, and `go.sum` if it uses packages. Tests are a package of their own in `tests/`.
  - Rust: `Cargo.toml` and a committed `Cargo.lock`. Tests in `tests/` are found by themselves.
  - Java: `pom.xml` with `<testSourceDirectory>tests</testSourceDirectory>`, or `build.gradle` with
    `sourceSets { test { java { srcDirs = ['tests'] } } }`. Use the installed `mvn` or `gradle`, not a wrapper.
  - C and C++: `CMakeLists.txt` with `enable_testing()` and `add_test`. GoogleTest is installed.
  - JavaScript: `package.json` with a `test` script that runs `tests/`, and a committed `package-lock.json`
- Do not edit or delete existing tests to make them pass. Adding new ones is good.
- Do not change `check.sh` or this file.
- Before you finish, run `./check.sh <name>` from the top folder and fix every problem.
- Commit your work. Do not commit downloaded packages, build output or secrets.
