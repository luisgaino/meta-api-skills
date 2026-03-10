from setuptools import setup, find_packages

setup(
    name='meta-api-skills',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        # Add your meta-api dependencies here
        'meta-api-client',
    ],
)