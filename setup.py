from setuptools import find_packages, setup
from typing import List



def get_requirements(file_path: str) -> List[str]:
    """This function will return the list of requirements"""
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]
        requirements = [req for req in requirements if req.strip() != "" and not req.startswith("-e")]
    return requirements


setup(

name="ml_project",
    version="0.1.0",
    author="Mahi",
    author_email="mahtab.mahi708@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt")




)