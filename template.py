from e2b import Template, wait_for_port

template = (
    Template()
    .from_image("ubuntu:22.04")
    .run_cmd([
        "sudo apt-get update",
        "sudo apt-get install -y curl wget git sudo",
        "curl -fsSL https://code-server.dev/install.sh | sudo sh",
        "sudo apt-get clean",
        "sudo rm -rf /var/lib/apt/lists/*",
    ])
    .set_envs({
        "PASSWORD": "",
        "BIND_ADDR": "0.0.0.0:8181",
    })
    .set_start_cmd(
        "code-server --bind-addr 0.0.0.0:8181 --auth none",
        wait_for_port(8181),
    )
)
