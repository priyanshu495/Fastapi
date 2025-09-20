from .utils import *
from ..router.users import get_db, get_current_user
from fastapi import status
from ..models import Users


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_return_details(test_user):
    response = client.get('/users/details')
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] == 'someusername'
    
    
def test_chaange_password(test_user):
    response = client.put('/users/password', json = {'password' : 'testpassword', 'new_password' : '123456789'})
    
    assert response.status_code == status.HTTP_204_NO_CONTENT
    

def test_change_password_invalid(test_user):
    response = client.put('/users/password', json = {'password' : 'testpassword1', 'new_password' : '123456789'})
    
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail' : "Error on password change"}
    
def test_change_phone_number(test_user):
    response = client.put('/users/phone_number/9808565137')
    
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    
    
    
    
    