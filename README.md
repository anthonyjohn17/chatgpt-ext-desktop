# ChatGPT Extensions & Desktop Toolkit

macOS-focused automation and docs for tying together the **official ChatGPT desktop app**, useful **Chrome extensions**, optional **Python** helpers, and an **API key** workflow. This repository exists as a **portfolio-facing** project by [John Anthony](https://github.com/anthonyjohn17): clear scripts, repeatable setup, and a small configuration manager—not a fork of ChatGPT or any third-party client.

---

## Highlights

| Piece | Purpose |
|--------|----------|
| [`install_chatgpt_extensions.sh`](./install_chatgpt_extensions.sh) | One-shot macOS installer: Homebrew checks, ChatGPT `.dmg`, Python deps, `~/bin` helpers, extension URLs |
| [`chatgpt_config_manager.py`](./chatgpt_config_manager.py) | CLI for status, desktop/web launch, contexts, extension store links, and API smoke tests |
| [`QUICK_START.md`](./QUICK_START.md) | Short path from clone to usage |
| [`ChatGPT_Extension_Setup_Guide.md`](./ChatGPT_Extension_Setup_Guide.md) | Longer reference: integrations, snippets, checklist |

Designed for workflows that blend **research**, **coding**, **writing**, and optional **trading-oriented** prompts (context strings only—you bring data and judgment).

---

## Requirements

- **macOS** (scripts assume `darwin` and `open`, `hdiutil`, Chrome Web Store URLs)
- **Python 3** (for `chatgpt_config_manager.py` and optional API calls)
- **Homebrew** (installer can bootstrap it)
- **[OpenAI API key](https://platform.openai.com/api-keys)** if you use `test-api` / API examples (never commit keys)

Dependencies are listed in [`requirements.txt`](./requirements.txt).

---

## Quick install

```bash
git clone https://github.com/anthonyjohn17/chatgpt-ext-desktop.git
cd chatgpt-ext-desktop
chmod +x install_chatgpt_extensions.sh
./install_chatgpt_extensions.sh
```

Then configure the CLI:

```bash
python3 chatgpt_config_manager.py setup
# or non-interactively:
python3 chatgpt_config_manager.py set-key "$OPENAI_API_KEY"
python3 chatgpt_config_manager.py status
python3 chatgpt_config_manager.py open desktop
```

For a concise command reference, open [`QUICK_START.md`](./QUICK_START.md).

---

## CLI reference (`chatgpt_config_manager.py`)

| Command | Description |
|---------|--------------|
| `setup` | Interactive wizard (API key, desktop install prompt, extensions) |
| `status` | Desktop app, API key, extensions count, integrations flags |
| `install-desktop` | Download and install official ChatGPT app to `/Applications` |
| `install-ext "<name>"` | Open Chrome Web Store for named extension and track in local config |
| `list-ext` | Available vs installed extensions |
| `open desktop` / `open web` | Launch ChatGPT |
| `context <name>` | Print context prompt for `trading`, `writing`, `coding`, `research` |
| `test-api` | Minimal chat completion request |
| `set-key <key>` | Store key in `~/.chatgpt/config.json` and `~/.chatgpt_env` |

Config lives under `~/.chatgpt/`; environment template in `~/.chatgpt_env`. **Do not commit API keys or Notion tokens.**

---

## Security & privacy

For how to report vulnerabilities in this repo, see [SECURITY.md](./SECURITY.md).

- Keys and tokens belong in `~/.chatgpt_env` or your shell environment—**not** in git.
- Browser extensions and unofficial desktop clients are **third-party**; review permissions before installing.
- The installer may run `pip install` and create scripts under `~/bin`; inspect anything you run in production.

---

## Repository layout

```
chatgpt-ext-desktop/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
├── requirements.txt
├── install_chatgpt_extensions.sh   # macOS bootstrap
├── chatgpt_config_manager.py       # Python CLI
├── QUICK_START.md
└── ChatGPT_Extension_Setup_Guide.md
```

---

## Contributing

See [`CONTRIBUTING.md`](./CONTRIBUTING.md). This is a personal portfolio repo; small, focused PRs and issues are welcome if you find bugs or want to harden portability (e.g. Linux variants).

---

## License

[MIT](./LICENSE) — Copyright (c) John Anthony.

---

## Disclaimer

This project is **not affiliated with OpenAI**. ChatGPT, Chrome, and named extensions are trademarks or products of their respective owners. Trading and market examples are **educational** only; not financial advice.
