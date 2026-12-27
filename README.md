# blogpam

## Regression checks

The API helper returns application/json. Dates retain ISO format and time values remain seconds since midnight. The helper tests do not initialize the blog database or email services.

In a clean Python 3.12 environment:

```sh
python -m pip install 'Django>=5.2,<5.3'
python -m unittest discover -s checks -v
```
