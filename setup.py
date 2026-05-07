import os
import sys
from setuptools import setup, find_packages, Extension

USE_NATIVE = os.environ.get("SPECTRIX_PURE_PYTHON", "0") != "1"

try:
    from setuptools.command.build_ext import build_ext as _build_ext
except ImportError:
    USE_NATIVE = False


class BuildExt(_build_ext):
    def build_extensions(self):
        try:
            _build_ext.build_extensions(self)
        except Exception:
            print("spectrix: C++ extension build failed, using pure Python fallback")

    def run(self):
        try:
            _build_ext.run(self)
        except Exception:
            print("spectrix: C++ extension build skipped")


ext_modules = []
if USE_NATIVE:
    ext_modules.append(
        Extension(
            "spectrix._spectrix_native",
            sources=[
                os.path.join("src", "spectrix_core.cpp"),
                os.path.join("src", "module.cpp"),
            ],
            include_dirs=[os.path.join("src")],
            language="c++",
            extra_compile_args=["-std=c++11", "-O2"] if sys.platform != "win32" else ["/O2"],
        )
    )

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="spectrix",
    version="1.0.0",
    author="MERO",
    author_email="mero@spectrix.dev",
    description="high performance terminal RGB color engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/6x-u/spectrix",
    packages=find_packages(),
    ext_modules=ext_modules,
    cmdclass={"build_ext": BuildExt} if USE_NATIVE else {},
    python_requires=">=3.6",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: C++",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
        "Topic :: Terminals",
        "Topic :: Software Development :: Libraries",
        "Environment :: Console",
        "Intended Audience :: Developers",
    ],
    keywords="terminal color rgb ansi gradient style console",
    project_urls={
        "Source": "https://github.com/6x-u/spectrix",
        "Tracker": "https://github.com/6x-u/spectrix/issues",
    },
)
