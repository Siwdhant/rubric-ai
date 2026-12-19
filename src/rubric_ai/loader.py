import yaml


def load_test(path):
    with open(path, encoding='utf-8') as f:
        test = yaml.safe_load(f)
    if 'name' not in test:
        raise ValueError(f"Missing required field 'name' in test file: {path}")
    return test