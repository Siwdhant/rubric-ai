import pytest
from rubric_ai.loader import load_test


def test_load_test_reads_first_example():
    test = load_test('examples/five-fresher-questions.yaml')
    assert test['name'] == 'five-fresher-questions'
    # add two more asserts below
    assert test['threshold'] == 1
    assert len(test['checks'])== 2
    

def test_load_test_rejects_missing_name(tmp_path):
    bad_file = tmp_path / "bad.yaml"
    bad_file.write_text("input: hi\nthreshold: 1.0\nchecks: []", encoding="utf-8")   # fill the YAML text here
    with pytest.raises(ValueError):
        load_test(bad_file)    
 

def test_load_test_rejects_missing_input(tmp_path):
    bad_file=tmp_path / "bad.yaml"
    bad_file.write_text("name: test\nthreshold: 1.0\nchecks: []", encoding="utf-8")   # fill the YAML text here  
    with pytest.raises(ValueError):
        load_test(bad_file)    