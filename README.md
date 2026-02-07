# GitHub README Generator

Generate professional, polished README.md files for your GitHub projects with a single command.

## Features

- **Smart Section Generation** - Automatically creates standard sections (Installation, Usage, Contributing, License)
- **Multiple Language Templates** - Optimized templates for Python, JavaScript, Go, Rust, and more
- **Badge Auto-Detection** - Adds relevant Shields.io badges based on project type
- **Professional Formatting** - Clean, consistent markdown structure
- **Interactive Mode** - Guided prompts or direct CLI arguments

## Installation

```bash
pip install readme-generator
```

Or clone and install locally:

```bash
git clone https://github.com/aiden-backstack/github-readme-generator.git
cd github-readme-generator
pip install -e .
```

## Usage

### Interactive Mode

```bash
readme-gen
```

Follow the prompts to generate your README.

### Command Line Mode

```bash
readme-gen --title "My Project" \
           --description "A short description" \
           --language python \
           --features "Feature 1" "Feature 2" "Feature 3" \
           --install "pip install my-project" \
           --usage "python main.py"
```

### Programmatic Usage

```python
from readme_generator import generate_readme

readme = generate_readme(
    title="My Project",
    description="A short description of the project",
    language="python",
    features=["Feature 1", "Feature 2", "Feature 3"],
    install_command="pip install my-project",
    usage_example="python main.py",
    author="Your Name",
    email="your@email.com"
)

with open("README.md", "w") as f:
    f.write(readme)
```

## Supported Languages

- Python
- JavaScript / TypeScript
- Go
- Rust
- Java
- C/C++
- Ruby
- PHP

## Example Output

```markdown
# Project Name

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)

A short description of the project.

## Features

- Feature 1
- Feature 2
- Feature 3

## Installation

```bash
pip install my-project
```

## Usage

```bash
python main.py
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the MIT License.

## Contact

Your Name - [@twitter_handle](https://twitter.com/twitter_handle) - email@example.com
```

## License

MIT License - feel free to use in your own projects.
