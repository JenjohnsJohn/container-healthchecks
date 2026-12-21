# container-healthchecks

Probe a local HTTP readiness endpoint with a bounded timeout.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py 8080` inside a container. Exit 0 means the loopback /ready endpoint returned HTTP 200. Exit 1 means the endpoint failed. Start the dependency and repeat the probe before routing traffic.

## Limitations

IPv4 loopback HTTP only. The timeout applies to socket operations. Redirects fail the probe.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
