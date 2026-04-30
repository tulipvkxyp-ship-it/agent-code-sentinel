from setuptools import setup, find_packages

setup(
    name="agent-code-sentinel",
    version="0.1.0",
    description="Multi-Agent AI-Powered Code Review & Security Analysis System",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Agent Code Sentinel Contributors",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "rich>=13.0",
        "jinja2>=3.1",
        "pyyaml>=6.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "pytest-asyncio>=0.21"],
    },
    entry_points={
        "console_scripts": [
            "sentinel=sentinel.__main__:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Topic :: Software Development :: Quality Assurance",
    ],
)
