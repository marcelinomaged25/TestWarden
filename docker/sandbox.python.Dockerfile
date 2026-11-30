# Sandbox image for Python targets (Appendix D). The sandbox manager applies
# the run options of Appendix D to every container: no network, read-only
# root, tmpfs for output, non-root user, 512 MB memory, 60 second timeout.
FROM python:3.11-slim
RUN useradd -m -u 10001 runner
RUN pip install --no-cache-dir pytest coverage mutmut pytest-timeout
USER runner
WORKDIR /work
