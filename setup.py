from setuptools import setup, find_packages

setup(
    name='ai-copilot-driving-assistant',
    version='1.0.0',
    description='AI-based real-time driving decision agent',
    author='Your Name',
    author_email='your.email@example.com',
    packages=find_packages(),
    install_requires=[
        'streamlit>=1.28.0',
        'opencv-python>=4.8.1',
        'numpy>=1.24.3',
        'pandas>=2.0.3',
        'scikit-learn>=1.3.0',
        'scipy>=1.11.2',
        'plotly>=5.17.0',
        'requests>=2.31.0',
    ],
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Libraries',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)
