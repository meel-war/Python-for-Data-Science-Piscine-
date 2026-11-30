# ft_package

A simple Python package created as part of the 42 Python for Data Science Piscine.

## Description

This package provides a function to count the occurrences of a given element in a list.

## Installation

Build the package:

`python -m build`

Install it using pip:

`pip install ./dist/ft_package-0.0.1-py3-none-any.whl`

## Usage

```python
from ft_package import count_in_list

print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
```

## Author

meel-war — École 42

## License

MIT License.