
import pytest


@pytest.mark.xfail
def test_first_testcase():
    msg = 'hello'
    assert msg == 'hi' , 'message does not match'




@pytest.mark.xfail
def test_second_testcase():   
    a= 4
    b= 6
    c= 10
    assert a + b == c , 'sum does not match'


@pytest.mark.xfail
def test_third_testcase():
    msg = 'hello'
    assert msg == 'hello' , 'message match'

@pytest.mark.smoke
def test_crossBrowser(crossBrowser):
    print(crossBrowser)
