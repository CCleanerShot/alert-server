# Summary

An internal tool for quickly hosting `ntfy`-based servers for alerts, is meant to be used in conjunction with other services.

# Limitations
There is a stock `.env.example` that is meant for local deployment/testing. At the moment, I have no need for running this on an actual home-server, and prefer to run it on a cloud server. This means that local stubbing does not work as cleanly, and you will need to fork the repository and set related secrets per the instructions below in order to replicate the procedures.

# Usage

1. Insert related secrets mentioned in `.github/_INFO.md` into "Settings" => "Secrets and variables" => "Actions" (`with environment: production`).
2. Manually trigger workflows in repository

# Workflow
- `.github/workflows/first-time-setup.yml` sets up the environment on a fresh Ubuntu-based server
- `config/server.yml`'s direct contents are replaced from `.github/scripts/push-changes/fix_yaml.py`
- `.github/workflows/push-changes.yml` works for auto re-deployment of the file changes of `config/server.yml` whenever a push to main branch is made