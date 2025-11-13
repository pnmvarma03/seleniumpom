import pytest
@pytest.mark.log
def test_demo_1():
    a=10
    b=9
    assert a==b+1, "here a is not equal to b"
    assert a==b, "here a is not equal to b"
def test_demo_2():
    assert "manvi"=="manvi", "both names are same"
    
def test_demo_3():
    assert "manvi"=="manvith", "both names are same"
    
    
def test_demo_4():
    assert "manvi12"=="manvi", "both names are same"
@pytest.mark.log
def test_demo_5():
    assert "manvi12"=="manvi12", "both names are same"
      