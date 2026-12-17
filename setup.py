import os

from setuptools import find_packages, setup

__copyright__ = (
    "Flensburg University of Applied Sciences,"
    "Europa-Universität Flensburg, Centre for Sustainable Energy Systems"
    "Reiner-Lemoine-Institut"
)
__license__ = "GNU Affero General Public License Version 3 (AGPL-3.0)"
__author__ = ("wolf_bunke, maltesc, ClaraBuettner, KathiEsterl, "
              "MoritzSchloesser, joda9")


def read(fname):
    return open(os.path.join(os.path.dirname(__file__), fname)).read()


req = [
    "edisgo >= 0.4.0",
    "egoio",
    "etrago == 0.11.1",
]

dev_req = [
    "pre-commit",
    "black",
    "isort",
    "pyupgrade",
    "flake8",
]

doc_req = ["numpydoc", "sphinxcontrib.httpdomain", "sphinx-jsondomain"]

full_req = list(set(dev_req + doc_req))

extras = {
    "dev": dev_req,
    "doc": doc_req,
    "full": full_req,
}


setup(
    name="eGo",
    version="0.4.0",
    author="wolfbunke, maltesc, ClaraBuettner, KathiEsterl, MoritzSchloesser, joda9",
    author_email="",
    description=("A cross-grid-level electricity grid and storage optimization tool."),
    long_description=read("README.rst"),
    url="https://github.com/openego/eGo",
    license="GNU Affero General Public License Version 3 (AGPL-3.0)",
    packages=find_packages(),
    package_dir={"ego": "ego"},
    include_package_data=True,
    install_requires=req,
    extras_require=extras,
    package_data={
        "ego": [os.path.join("tools", "*.json")] + [os.path.join("", "*.json")],
    },
)
