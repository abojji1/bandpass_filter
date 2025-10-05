from setuptools import setup, find_packages

setup(
    name='bandpass_filter',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'PySpice>=1.5',
        'matplotlib>=3.7',
        'numpy>=1.25'
    ],
    author='abojji1',
    description='Automatic RLC Bandpass Filter Design and Simulation',
)