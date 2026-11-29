# Security Policy

## Supported versions

Only the `main` branch is maintained. There are no released versions.

## Scope

dsa-lab is a library and a local command-line drill; nothing is deployed. `python drill.py --check` imports and
runs the attempt file you wrote, through the test suite. It is not sandboxed, so only check files you wrote or
trust.

## Reporting a vulnerability

Report vulnerabilities privately through GitHub: open the repository's **Security** tab and choose
**Report a vulnerability**. Do not open a public issue for a security problem.

Please include the affected file or command, the steps to reproduce, and the impact. You can expect an
acknowledgement within seven days.
