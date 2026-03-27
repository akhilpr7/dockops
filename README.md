# dockops 🐳

A developer CLI for common Docker tasks — clean, scaffold, inspect.

![Python](https://img.shields.io/badge/python-3.8+-blue)
![PyPI](https://img.shields.io/pypi/v/dockops)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Install

```bash
pip install dockops
```

---

## Commands

### `dockops clean`
Remove stopped containers, dangling images, unused volumes and networks in one shot.

```bash
dockops clean          # with confirmation prompt
dockops clean --force  # skip confirmation
```


### `dockops ports`
See all ports in use and which container owns them.

```bash
dockops ports
```

---

### `dockops health`
View health status, uptime, CPU%, and memory of all running containers.

```bash
dockops health         # running containers only
dockops health --all   # include stopped containers
```

---

## Requirements

- Python 3.8+
- Docker running locally

---

## License

MIT
