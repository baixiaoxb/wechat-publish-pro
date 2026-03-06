#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for wechat-publish-pro
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="wechat-publish-pro",
    version="1.0.0",
    author="OpenClaw Team",
    author_email="openclaw@example.com",
    description="微信公众号自动化发布工具 - 图片上传、Markdown 转 HTML、草稿箱保存、预览/群发全流程",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/openclaw/wechat-publish-pro",
    project_urls={
        "Bug Tracker": "https://github.com/openclaw/wechat-publish-pro/issues",
        "Documentation": "https://github.com/openclaw/wechat-publish-pro#readme",
        "Source Code": "https://github.com/openclaw/wechat-publish-pro",
    },
    packages=find_packages(),
    scripts=[
        "scripts/wechat_publish_article.py",
        "scripts/wechat_upload_image.py",
        "scripts/wechat_markdown_to_html.py",
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
        "Pillow>=9.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    include_package_data=True,
    keywords="wechat mp official-account publish automation markdown",
    license="MIT",
)
