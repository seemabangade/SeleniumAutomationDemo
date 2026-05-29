import pytest


@pytest.mark.usefixtures("setup")
class TestExample:


    def test_fourth_testcase(self):
        msg = 'hello'
        assert msg == 'hello' , 'message matched'


    def test_fifth_testcase(self):
        print("I will be exceuting fifth test")