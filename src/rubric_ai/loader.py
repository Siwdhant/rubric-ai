import yaml

REQUIRED_FIELDS = ['name', 'input', 'threshold', 'checks']

def load_test(path):
    with open(path, encoding='utf-8') as f:
        test = yaml.safe_load(f)
    
    for field in REQUIRED_FIELDS:
        if field not in test:
            raise ValueError(f"Missing required field '{field}' in test file '{path}'")
    return test 