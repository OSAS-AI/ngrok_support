from pyngrok import ngrok, conf


def _host_header_policy(host_header: str) -> dict:
    """Traffic Policy that rewrites the Host header sent to the upstream.

    Newer ngrok agents (endpoints API) no longer accept the legacy
    ``host_header`` tunnel option, so the rewrite is done with a policy.
    """
    return {
        "on_http_request": [
            {
                "actions": [
                    {
                        "type": "add-headers",
                        "config": {"headers": {"host": host_header}},
                    }
                ]
            }
        ]
    }


def connect_ngrok(addr: int = 11434,
                  proto: str = "http",
                  host_header: str | None = "localhost:11434",
                  auth_token: str | None = None,
                  bind_host: str | None = None) -> str:
    ngrok.kill()

    if auth_token:
        conf.get_default().auth_token = auth_token

    if bind_host and bind_host not in ["localhost", "127.0.0.1", ""]:
        addr = f"{bind_host}:{addr}"

    connect_kwargs = {
        "addr": addr,
        "proto": proto,
    }

    # Host header only makes sense for HTTP tunnels.
    if proto == "http" and host_header:
        connect_kwargs["traffic_policy"] = _host_header_policy(host_header)

    return ngrok.connect(**connect_kwargs).public_url


def disconnect_ngrok() -> None:
    ngrok.kill()
