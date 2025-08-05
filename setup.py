#!/usr/bin/env python3
"""
Sylvia Voice Assistant - Setup Script
For packaging and distribution
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Sylvia Voice Assistant - A smart voice assistant for Windows"

# Read requirements from requirements.txt
def read_requirements():
    req_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

setup(
    name="sylvia-voice-assistant",
    version="0.1.0",
    author="Your Name",  # Replace with your name
    author_email="your.email@example.com",  # Replace with your email
    description="A smart voice assistant for Windows desktop control",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/sylvia",  # Replace when you create the repo
    
    packages=find_packages(),
    include_package_data=True,
    
    install_requires=read_requirements(),
    
    extras_require={
        'dev': [
            'pytest>=6.0',
            'black>=21.0',
            'flake8>=3.9',
            'mypy>=0.812'
        ]
    },
    
    entry_points={
        'console_scripts': [
            'sylvia=main:main',
        ],
    },
    
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: System :: System Shells",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
    ],
    
    python_requires=">=3.7",
    
    keywords="voice assistant, speech recognition, desktop automation, windows control",
    
    project_urls={
        "Bug Reports": "https://github.com/shuaibu-oluwatunmise/sylvia/issues",
        "Source": "https://github.com/shuaibu-oluwatunmise/sylvia",
        "Documentation": "https://github.com/shuaibu-oluwatunmise/sylvia/blob/main/README.md",
    },
)