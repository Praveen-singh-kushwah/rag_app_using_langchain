
from setuptools import find_packages, setup

setup(
    name="qa-system-haystack",
    version="0.0.1",
    author="sunny",
    author_email="sunny.savita@ineuron.ai",
    packages=find_packages(),
    install_requires=[
        "pinecone-haystack",
        "haystack-ai",
        "fastapi",
        "uvicorn[standard]",
        "python-dotenv"
    ]
)
