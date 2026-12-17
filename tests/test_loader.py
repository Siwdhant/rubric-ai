from rubric_ai.loader import load_test


def test_load_test_reads_first_example():
    test = load_test('examples/five-fresher-questions.yaml')
    assert test['name'] == 'five-fresher-questions'
    # add two more asserts below
    assert test['threshold'] == 1
    assert len(test['checks'])== 2
    