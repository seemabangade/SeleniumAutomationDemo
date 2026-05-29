import pytest

from conftest import dataLoad

@pytest.mark.usefixtures("dataLoad")
class TestExample2:
    def test_sixth_testcase(self, dataLoad):
        print(dataLoad[2])