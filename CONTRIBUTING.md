# Contributing to Agent Code Sentinel

Thanks for your interest in contributing! 🎉

## How to Contribute

### Reporting Bugs
- Use GitHub Issues
- Include steps to reproduce
- Include Python version and OS

### Suggesting Features
- Open an Issue with the "enhancement" label
- Describe the use case

### Pull Requests
1. Fork the repo
2. Create a branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Add tests
5. Run tests: `pytest`
6. Submit PR

## Development Setup

```bash
git clone https://github.com/yourusername/agent-code-sentinel.git
cd agent-code-sentinel
pip install -e ".[dev]"
pytest
```

## Adding a New Agent

1. Create `sentinel/agents/myagent.py`
2. Inherit from `BaseAgent`
3. Implement `analyze()` method
4. Register in `coordinator.py` AGENT_MAP
5. Add tests

## Code Style
- Follow PEP 8
- Use type hints
- Add docstrings
- Keep functions focused

## License
By contributing, you agree your contributions will be licensed under MIT.
