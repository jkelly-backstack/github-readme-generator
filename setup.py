from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="readme-generator",
    version="1.0.0",
    author="Aiden Cole",
    author_email="aiden@example.com",
    description="Generate professional README.md files for GitHub projects",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/aiden-backstack/github-readme-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "dev": ["twine", "wheel"],
    },
    entry_points={
        "console_scripts": [
            "readme-gen=readme_generator:main",
        ],
    },
    include_package_data=True,
    keywords="github, readme, markdown, documentation, generator",
    project_urls={
        "Bug Reports": "https://github.com/aiden-backstack/github-readme-generator/issues",
        "Source": "https://github.com/aiden-backstack/github-readme-generator",
    },
)
