from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in anansi_pharma_management/__init__.py
from anansi_pharma_management import __version__ as version

setup(
	name="anansi_pharma_management",
	version=version,
	description="Pharma Management Module for ERPNext",
	author="Anansi",
	author_email="admin@anansi.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
