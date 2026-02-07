#!/usr/bin/env python3
"""
GitHub README Generator

Generate professional README.md files for GitHub projects.
"""

import argparse
import sys
from typing import List, Optional


def generate_readme(
    title: str,
    description: str,
    language: str = "python",
    features: Optional[List[str]] = None,
    install_command: str = "",
    usage_example: str = "",
    author: str = "",
    email: str = "",
    github_username: str = "",
    twitter_handle: str = "",
    license_type: str = "MIT",
) -> str:
    """
    Generate a professional README.md file.
    
    Args:
        title: Project title
        description: Short project description
        language: Programming language (python, javascript, go, rust, etc.)
        features: List of feature strings
        install_command: Installation command
        usage_example: Usage example command
        author: Author name
        email: Author email
        github_username: GitHub username
        twitter_handle: Twitter handle
        license_type: License type
    
    Returns:
        Generated README markdown string
    """
    features = features or []
    
    # Language to badge color mapping
    language_colors = {
        "python": "Python-3.8+-green.svg",
        "javascript": "JavaScript-F7DF1E.svg",
        "typescript": "TypeScript-3178C6.svg",
        "go": "Go-00ADD8.svg",
        "rust": "Rust-DEA584.svg",
        "java": "Java-ED8B00.svg",
        "cpp": "C++-00599C.svg",
        "c": "C-A8B9CC.svg",
        "ruby": "Ruby-CC342D.svg",
        "php": "PHP-777BB4.svg",
    }
    
    badge_color = language_colors.get(language.lower(), "Language-gray.svg")
    badge_language = language.capitalize()
    
    # Build badges section
    badges = f"""![License](https://img.shields.io/badge/License-{license_type}-blue.svg)
![{badge_language}](https://img.shields.io/badge/{badge_language}-{badge_color})"""
    
    # Build features section
    features_section = ""
    if features:
        features_section = "\n\n## Features\n\n"
        for feature in features:
            features_section += f"- {feature}\n"
    
    # Build installation section
    install_section = ""
    if install_command:
        install_section = f"""## Installation

```bash
{install_command}
```"""
    
    # Build usage section
    usage_section = ""
    if usage_example:
        usage_section = f"""## Usage

```bash
{usage_example}
```"""
    
    # Build contact section
    contact_parts = []
    if author:
        if github_username:
            contact_parts.append(f"{author} - [@{github_username}](https://github.com/{github_username})")
        else:
            contact_parts.append(author)
        if email:
            contact_parts.append(f"- {email}")
    elif github_username:
        contact_parts.append(f"[@{github_username}](https://github.com/{github_username})")
    
    contact_section = ""
    if contact_parts:
        contact_section = "\n\n## Contact\n\n" + " - ".join(contact_parts)
        if twitter_handle and "@" not in twitter_handle:
            contact_section += f" - [@{twitter_handle}](https://twitter.com/{twitter_handle})"
    
    # Build full README
    readme = f"""# {title}

{badges}

{description}{features_section}{install_section}{usage_section}

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the {license_type} License.{contact_section}
"""
    
    return readme


def interactive_mode() -> str:
    """Run interactive prompts to generate README."""
    print("GitHub README Generator - Interactive Mode\n")
    
    title = input("Project Title: ").strip()
    description = input("Short Description: ").strip()
    
    print("\nSupported languages: python, javascript, typescript, go, rust, java, cpp, c, ruby, php")
    language = input("Programming Language [python]: ").strip() or "python"
    
    print("\nFeatures (one per line, empty to finish):")
    features = []
    while True:
        feature = input("  Feature: ").strip()
        if not feature:
            break
        features.append(feature)
    
    install_command = input("\nInstallation Command (e.g., pip install my-project): ").strip()
    usage_example = input("Usage Example (e.g., python main.py): ").strip()
    
    print("\nOptional Information:")
    author = input("  Author Name: ").strip()
    email = input("  Email: ").strip()
    github_username = input("  GitHub Username: ").strip()
    twitter_handle = input("  Twitter Handle (without @): ").strip()
    license_type = input("  License [MIT]: ").strip() or "MIT"
    
    return generate_readme(
        title=title,
        description=description,
        language=language,
        features=features,
        install_command=install_command,
        usage_example=usage_example,
        author=author,
        email=email,
        github_username=github_username,
        twitter_handle=twitter_handle,
        license_type=license_type,
    )


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate professional README.md files for GitHub projects",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    parser.add_argument("--title", "-t", help="Project title")
    parser.add_argument("--description", "-d", help="Short project description")
    parser.add_argument("--language", "-l", default="python", help="Programming language")
    parser.add_argument("--features", "-f", nargs="+", help="Project features")
    parser.add_argument("--install", "-i", help="Installation command")
    parser.add_argument("--usage", "-u", help="Usage example")
    parser.add_argument("--author", help="Author name")
    parser.add_argument("--email", help="Author email")
    parser.add_argument("--github", help="GitHub username")
    parser.add_argument("--twitter", help="Twitter handle")
    parser.add_argument("--license", default="MIT", help="License type")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    parser.add_argument(
        "--interactive", "-I",
        action="store_true",
        help="Run in interactive mode",
    )
    
    args = parser.parse_args()
    
    # Interactive mode
    if args.interactive or not any([args.title, args.description]):
        readme_content = interactive_mode()
    else:
        if not args.title or not args.description:
            parser.error("--title and --description are required in CLI mode")
        
        readme_content = generate_readme(
            title=args.title,
            description=args.description,
            language=args.language,
            features=args.features or [],
            install_command=args.install or "",
            usage_example=args.usage or "",
            author=args.author or "",
            email=args.email or "",
            github_username=args.github or "",
            twitter_handle=args.twitter or "",
            license_type=args.license,
        )
    
    # Output
    if args.output:
        with open(args.output, "w") as f:
            f.write(readme_content)
        print(f"README.md written to {args.output}")
    else:
        print(readme_content)


if __name__ == "__main__":
    main()
