import pytest

def test_equal_or_not_equal():
    assert 3 == 3
    assert 3!=1
    

def test_is_instance():
    assert isinstance('this is string', str)
    assert not isinstance('this is not int', int)
    
    
def test_boolean():
    v = True
    assert v is True
    assert ('hello' == 'world') is False
    
    
def test_type():
    assert type("hello " is str)
    assert type('world' is not int)
    assert type(10 is int)
    
def test_gt_lt():
    assert 7>3
    assert 4<10
    
def test_list():
    num_list = [1,2,3,4,5]
    any_list = ['True', 'True']
    
    assert 1 in num_list
    assert all(num_list)
    assert all(any_list)
    


class Student:
    def __init__(self, first_name : str, last_name : str, major : str, years : int ):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years


@pytest.fixture
def default_student():
    return Student('john', 'doe', 'cs', 3)
      


def test_person(default_student):
    assert default_student.first_name == 'john'
    assert default_student.last_name == 'doe'
    assert default_student.major == 'cs'
    assert default_student.years == 3
    
    
    
