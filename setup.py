from setuptools import find_packages,setup
from typing import List


def get_requirements()->List[str]:
    """
    This function will return list of requirements
    """
    requirements_list:List[str] = []
    try:
        #open and read the requirements.txt file
        with open("requirements.txt","r") as file:
            # Read lines from the file
            lines = file.readlines()
            #process each line
            for line in lines:
                # strip whitesapces and newline charachters
                requirements = line.strip()
                if requirements and requirements != "-e .":
                    requirements_list.append(requirements)
        

    except Exception as e:
        raise (f"reaquirment.txt file not found {e}")
    
    return requirements_list



setup(
    name = "AI-TRAVEL-PLANNER",
    version = "0.0.1",
    author= "Omkar Gaikwad",
    author_email="omigaikwad.og@gmail.com",
    packages = find_packages(),
    install_requires = get_requirements()
    
)
