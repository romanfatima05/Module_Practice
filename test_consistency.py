def test_user_name(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    for user in users:
        user_id=user["id"]
        list_name = user["name"]
        detail_response = api_session.get(
            f"{base_url}/users/{user_id}"
        )
        assert detail_response.status_code == 200

        detail_data = detail_response.json()

        assert detail_data["id"] == user_id
        assert detail_data["name"] == list_name
#..........................................................................
def test_user_id(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    for user in users:
        user_id=user["id"]
        detail_response=api_session.get(f"{base_url}/users/{user_id}")
        assert detail_response.status_code==200
        detail_data=detail_response.json()
        assert detail_data["id"]==user_id

#..............................................................................................
def test_user_email(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    for user in users:
        user_id=user["id"]
        
        user_email=user["email"]
        detail_response=api_session.get(f"{base_url}/users/{user_id}")
        detail_data=detail_response.json()
        assert detail_data["id"] == user_id
        assert detail_data["email"]==user_email
#........................................................................................

import pytest
@pytest.mark.parametrize(
    "field",
    ["id","email","name"]
)
def test_multiple_users(api_session,base_url,field):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    for user in users:
        user_id = user["id"]
        detail_response=api_session.get(f"{base_url}/users/{user_id}")
        assert detail_response.status_code==200
        
        detail_data=detail_response.json()
        assert detail_data[field]==user[field]

#.................................................................................................

def test_unique_email_users(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    users=response.json()
    for i in range(len(users)):
         for j in range(i+1,len(users)):
            
            assert users[i]["email"] != users[j]["email"]

#....................................................................................................

#check there is duplication of email give invalid or fail
def test_duplicate_email_detection():
    emails = ["ali@example.com", "sara@example.com", "ali@example.com"]

    for i in range(len(emails)):
        for j in range(i + 1, len(emails)):
            assert emails[i] != emails[j]
#...............................................................................................

def test_user_count_consistency(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    user_count = len(users)
    successful_count = 0

    for user in users:
        user_id=user["id"]
        detail_response=api_session.get(f"{base_url}/users/{user_id}")
        
        assert detail_response.status_code==200
        successful_count+=1
    
    assert successful_count==user_count

#...................................................................................

def test_id_consistency(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200
    users=response.json()
    for i in range(len(users)):
        for j in range(i+1,len(users)):
            assert users[i]["id"]!=users[j]["id"]

        
#.....................................................................................
def test_users_response_time(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    assert response.status_code==200


    assert response.elapsed.total_seconds()<2
#...........................................................................................

def test_patch_user_name(api_session, base_url):
    user_id = 1

    updated_data = {
        "name": "Roman Updated"
    }

    response = api_session.patch(
        f"{base_url}/users/{user_id}",
        json=updated_data
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["name"] == updated_data["name"]

#....................................................

def test_patch_invalid_user_id(api_session, base_url):
    response = api_session.patch(
        f"{base_url}/users/9999",
        json={"name": "Roman Updated","id":"9999"}
    )

    assert response.status_code == 200
    data=response.json()
    assert "id" in data
    assert str(data["id"]) == "9999"
    assert data["name"] == "Roman Updated"
    print(data)

#...............................................................

def test_invalid_user_update(api_session,base_url):
    user_id=1
    original_response=api_session.get(f"{base_url}/users/{user_id}")
    assert original_response.status_code == 200

    original_data = original_response.json()
    original_email = original_data["email"]
    response=api_session.patch(f"{base_url}/users/{user_id}",
    json={"name":"Roman update"}
    )
    assert response.status_code==200
    data=response.json()
    assert data["name"]=="Roman update"
    assert data["email"]==original_email

#......................................................................
def test_email_user_type(api_session,base_url) :
    response=api_session.get(f"{base_url}/users/1") 
    assert response.status_code==200
    data=response.json()
    assert isinstance(data["email"],str)

#.................................................................API response-time thresholds

import time
def test_response_user_time(api_session,base_url):
    start=time.perf_counter()
    response=api_session.get(f"{base_url}/users")
    elapsed=time.perf_counter() - start
    assert response.status_code==200
    assert elapsed<2.0, f"API took {elapsed:.2f} seconds"


#........................................................two API responses contain the same data.

def test_user_data_matches(api_session, base_url):
    all_response = api_session.get(f"{base_url}/users")
    single_response = api_session.get(f"{base_url}/users/1")

    all_users = all_response.json()
    single_user = single_response.json()

    user_from_list = all_users[0]

    assert user_from_list["name"] == single_user["name"]
#........................................verify id
def test_user_id_match(api_session,base_url):
    all_response=api_session.get(f"{base_url}/users")
    single_response=api_session.get(f"{base_url}/users/1")
    all_user=all_response.json()
    single_user=single_response.json()
    user_from_list=all_user[0]
    assert user_from_list["id"]==single_user["id"]
    assert single_user["id"]==1
#........................................email verify
def test_user_email_match(api_session,base_url):
    all_response=api_session.get(f"{base_url}/users")
    single_response=api_session.get(f"{base_url}/users/1")
    all_user=all_response.json()
    single_user=single_response.json()
    user_from_list=all_user[0]
    assert user_from_list["email"]==single_user["email"]
    assert single_user["id"]==1

#.............................................:test_invalid_structure
def test_invalid_structure(api_session,base_url):
    response=api_session.get(f"{base_url}/users")
    users=response.json()
    assert isinstance(users,list)
    assert len(users)>0

#..............................................nested json date validation

def test_user_address_structure(api_session, base_url):
    response = api_session.get(f"{base_url}/users/1")
    user = response.json()

    assert "address" in user
    assert isinstance(user["address"], dict)
    assert "city" in user["address"]
    assert isinstance(user["address"]["city"], str)
#..................................................
from jsonschema import validate
def test_validate_schema(api_session,base_url):
    response=api_session.get(f"{base_url}/users/1")
    users=response.json()
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "address":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string"
                    }
                },
                    "required":["city"]
            }
        },
            "required":["name","address"]
        
    }
    validate(instance=users,schema=schema)

#.....................................................validation error
import pytest
from jsonschema import validate, ValidationError
def test_invalid_nested_schema():
    users = {
        "name":345,
        "address": {
            "city": "123"
        }
    }
    schema={
            "type":"object",
            "properties":{
                "name":{
                    "type":"string"
                },
                "address":{
                    "type":"object",
                    "properties":{
                        "city":{
                            "type":"string"
                        }
                    },
                        "required":["city"]
                }
            },
                "required":["name","address"]
            
        }
    with pytest.raises(ValidationError):
        validate(instance=users,schema=schema)

#.................................................addition properties

import pytest
from jsonschema import validate, ValidationError
def test_invalid_additional_schema():
    users = {
        "name":"Ali",
        "address": {
            "city": "123",
            "country": "Pakistan"
        }
    }
    schema={
            "type":"object",
            "properties":{
                "name":{
                    "type":"string"
                },
                "address":{
                    "type":"object",
                    "properties":{
                        "city":{
                            "type":"string",
                        
                    }     
                        
                    },
                        "additionalProperties": False,
                        "required":["city"]
                }
            },
                "required":["name","address"]
            
        }
    with pytest.raises(ValidationError):
        validate(instance=users,schema=schema)



#...........................................
import pytest
from jsonschema import validate, ValidationError
def test_invalid_missing_schema():
    users = {
        "name":"Ali",
        "address": {
            #"city": "123",
            "country": "Pakistan"
        }
    }
    schema={
            "type":"object",
            "properties":{
                "name":{
                    "type":"string"
                },
                "address":{
                    "type":"object",
                    "properties":{
                        "country":{
                            "type":"string",
                        
                    }     
                        
                    },
                        "additionalProperties": False,
                        "required":["city"]
                }
            },
                "required":["name","address"]
            
        }
    with pytest.raises(ValidationError):
        validate(instance=users,schema=schema)
#....................................................wrong data type
from jsonschema import validate,ValidationError
def test_wrong_data():
    users={
        "name":123,
        "address":{
            "city":123
        }

    }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "address":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string"
                    }
                },
                "required":["city"]
                }
        },
        "required":["name","address"]
    }
    with pytest.raises(ValidationError):
        validate(instance=users,schema=schema)

#...................................................................draft7validator
from jsonschema import Draft7Validator
def test_all_errors():
    users={
        "name":1234,
        "address":{
          "city":1234
        }
    }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "address":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string"
                    }
                },
                "required":["city"]
            }
        },
        "required":["name","address"]

    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(users))
    #assert len(errors)==2
    for error in errors:
        print("\n--- Validation Error ---")
        print("Field:", list(error.path))
        print(error.message)
        print("Failed rule:", error.validator)
        print("Expected:", error.validator_value)
    assert len(errors)==2

#.................................................................
from jsonschema import Draft7Validator

def test_collct_error():

    users = {
        "address": {
            "city": "Bahawalpur",
            "country": "Pakistan"
        },
        "age": 22
    }

    schema = {
        "type": "object",
        "properties": {
            "name": {
                "type": "string"
            },
            "address": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    }
                },
                "required": ["city"],
                "additionalProperties": False
            }
        },
        "required": ["name", "address"],
        "additionalProperties": False
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("\n--- Validation Error ---")
        print("Field:", list(error.path))
        print("Message:", error.message)
        print("Failed rule:", error.validator)
        print("Expected:", error.validator_value)

    assert len(errors) == 3

#...........................................validate multiple user records together
def test_multiple_records():
    users=[
        {"id":1,"name":"Ali","email":"sara@gmail.com"},
        {"id":"2","name":123,"email":"sar@gmail.com"},
        {"id":3,"name":"Al","email":"saa@gmail.com"}
    ]
    schema={
        "type":"array",
        "items": {
        "type": "object",
        "properties":{
            "id":{"type":"integer"},
            "name":{
                "type":"string"
            },
             "email":{
                 "type":"string"
            }
        },
        "required":["id","name","email"]
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(users))
    for error in errors:
       
        print("field",list(error.path))
        print("failed",error.message)
        assert len(errors)==2
#...........................................email validator(format)

def test_multiple1_records():
    users=[
        {"id":1,"name":"Ali","email":"sara@gmail.com"},
        {"id":"2","name":123,"email":"sar@gmail.com"},
        {"id":3,"name":"Al","email":"sa"}
    ]
    schema={
        "type":"array",
        "items": {
        "type": "object",
        "properties":{
            "id":{"type":"integer"},
            "name":{
                "type":"string"
            },
             "email":{
                 "type":"string",
                 "format":"email"
            }
        },
        "required":["id","name","email"]
        }
    }
    validator=Draft7Validator(schema,format_checker=Draft7Validator.FORMAT_CHECKER)
    errors=list(validator.iter_errors(users))
    for error in errors:
       
        print("field",list(error.path))
        print("failed",error.message)
        assert len(errors)==3
#.................................missing email
def test_multiple2_records():
    users=[
        {"id":1,"name":"Ali","email":"sara@gmail.com"},
        {"id":"2","name":123,"email":"sar@gmail.com"},
        {"id":3,"name":"Al"}
    ]
    schema={
        "type":"array",
        "items": {
        "type": "object",
        "properties":{
            "id":{"type":"integer"},
            "name":{
                "type":"string"
            },
             "email":{
                 "type":"string",
                 "format":"email"
            }
        },
        "required":["id","name","email"]
        }
    }
    validator=Draft7Validator(schema,format_checker=Draft7Validator.FORMAT_CHECKER)
    errors=list(validator.iter_errors(users))
    for error in errors:
       
        print("field",list(error.path))
        print("failed",error.message)
        assert len(errors)==3

#.......................................aditional
def test_multiple3_records():
    users=[
        {"id":1,"name":"Ali","email":"sara@gmail.com","age":21},
        {"id":"2","name":123,"email":"sar@gmail.com"},
        {"id":3,"name":"Al"}
    ]
    schema={
        "type":"array",
        "items": {
        "type": "object",
        "properties":{
            "id":{"type":"integer"},
            "name":{
                "type":"string"
            },
             "email":{
                 "type":"string",
                 "format":"email"
            }
        },
        "required":["id","name","email"],
        "additionalProperties":False
        }
    }
    validator=Draft7Validator(schema,format_checker=Draft7Validator.FORMAT_CHECKER)
    errors=list(validator.iter_errors(users))
    for error in errors:
       
        print("field",list(error.path))
        print("failed",error.message)
        assert len(errors)==4
#......................................nested
from jsonschema import Draft7Validator

def test_nested_user():

    user = {
        "id": 1,
        "name": "Roman",
        "address": {
            "city": 123,
           
        }
    }

    schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer"},
            "name": {"type": "string"},
            "address": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"},
                    "zipcode": {"type": "string"}
                },
                "required": ["city", "zipcode"]
            }
        },
        "required": ["id", "name", "address"]
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print("Field:", list(error.path))
        print("Error:", error.message)

    assert len(errors) == 2
#.........................................
def test_nested_multiple_users():

    users = [
        {
            "id": 1,
            "name": "Ali",
            "address": {
                "city": "Bahawalpur",
                "zipcode": "63100"
            }
        },
        {
            "id": 2,
            "name": 123,
            "address": {
                "city": 456,
                "zipcode": "63000"
            }
        }
    ]

    schema = {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "address": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string"},
                        "zipcode": {"type": "string"}
                    },
                    "required": ["city", "zipcode"],
                    "additionalProperties": False
                }
            },
            "required": ["id", "name", "address"],
            "additionalProperties": False
        }
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Field:", list(error.path))
        print("Error:", error.message)

    assert len(errors) == 2

#.....................................deep nested json object
def test_deep_nested():
    users={
        "name":"Ali",
        "age":"123",
        "address":{
            "city":"bwp",
            "zipcode":"12345",
            "geo":{
                "lat":12356,
                "lng":"12800"
            }
                
        }
    }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "age":{
                "type":"integer"
            },
            "address":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string"
                    },
                    "zipcode":{
                        "type":"string"
                    },
                    "geo":{
                        "type":"object",
                        "properties":{
                            "lat":{
                                "type":"string"

                            },
                            "lng":{
                                 "type":"string"
                            }
                        },
                        "required":["lng","lat"]
                    }
                },
                "required":["city","zipcode","geo"],
                "additionalProperties":False
              
            }
        },
        "required":["name","age","address"],
        "additionalProperties":False

    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(users))
    for error in errors:
        print("failed",error.message)
        print("field",list(error.path))
        print("validate",error.validator)
        print("value",error.validator_value)
        assert len(errors)==2

#.........................................min,max items
def test_min_max_items():

    users = ["Ali","sara","ahmad","sara","ahmad"]

    schema = {
        "type": "array",
        "items": {"type": "string"},
        "minItems": 2,
        "maxItems": 4
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Error:", error.message)
        print("Rule:", error.validator)

    assert len(errors) == 1

#...........................unique item
def test_unique_items():

    users = ["Ali","sara","ahmad"]

    schema = {
        "type": "array",
        "items": {"type": "string"},
        "minItems": 2,
        "maxItems": 4,
    
        "uniqueItems":True
    }
    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Error:", error.message)
        print("Rule:", error.validator)

    assert len(errors) == 0

#..........................min,max properties
def test_min_max_properties():

    user = {
        "id": 1,
        "name": "Ali",
        "email": "ali@gmail.com"
    }

    schema = {
        "type": "object",
        "properties": {
           "id": {"type": "integer"},
            "name": {"type": "string"},
            "email": {"type": "string"}
        },
        "minProperties": 2,
        "maxProperties": 4
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print("Error:", error.message)
        print("Rule:", error.validator)

    assert len(errors) == 1

#...................................min
def test_min_properties():
    user = {
      "email": "ali@gmail.com",
      "age": 22
}
    schema = {
            "type": "object",
            "properties": {
               "id": {"type": "integer"},
                "name": {"type": "string"},
                "email": {"type": "string"}
            },
            "minProperties": 2,
            "required":["id","name"]
        }
    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))
    
    for error in errors:
            print("Error:", error.message)
            print("Rule:", error.validator)
    
    assert len(errors) == 2

#............maxproperties
def test_max_properties():
   user = {
     "id": 1,
     "name": "Ali",
     "email": "ali@gmail.com",
     "age": 22,
     "city": "Bahawalpur"
}
   schema = {
               "type": "object",
               "properties": {
                  "id": {"type": "integer"},
                   "name": {"type": "string"},
                   "email": {"type": "string"}
               },
               "maxProperties": 4,
               "required":["id","name","email"],
               "additionalProperties": False
           }
   validator = Draft7Validator(schema)
   errors = list(validator.iter_errors(user))
       
   for error in errors:
               print("Error:", error.message)
               print("Rule:", error.validator)
       
   assert len(errors) == 2

#numeric validation
def test_numeric():
    user={
        "age":45
    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "type":"integer",
                "maximum":40,
                "minimum":18
            }
        },
         "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value error",error.validator_value)
    assert len(errors)==1

#exclusive max
def test_numerics():
    user={
        "age":39
        

    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "type":"integer",
                
                "exclusiveMaximum":40
            }
        },
         "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value error",error.validator_value)
    assert len(errors)==0

#exclusive min
def test_numerics1():
    user={
        "age":19
        

    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "type":"integer",
                
                "exclusiveMinimum":18
            }
        },
         "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value error",error.validator_value)
    assert len(errors)==0

# multipleOf
def test_divisible():
    user={
        "age":23
        

    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "type":"integer",
                
                "multipleOf":5
            }
        },
         "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value error",error.validator_value)
    assert len(errors)==1

#.......................pattern 
def test_user_pattern():
    user={

        "name":"123ali"
    }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string",
                "pattern": "^\\d+[A-Za-z]+$"
            }
        },
        "required":["name"]
        
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value",error.validator_value)
    assert len(errors)==0
#enum
def test_status_enum():
    user={
    "status":"inacti"
    }
    schema={
        "type":"object",
        "properties":{
            "status": {
                "type": "string",
                 "enum": ["active", "inactive", "pending"]
            }
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value",error.validator_value)
    assert len(errors)==1

#................valu in enum
def test_status_num():
    user={
    "value":6
    }
    schema={
        "type":"object",
        "properties":{
            "value": {
                "type": "integer",
                 "enum": [5,6,7]
            }
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("field",error.message)
        print("value",error.validator_value)
    assert len(errors)==0

#.............................const
def test_const():
    user={
        "constant":"pakist"
    }
    schema={
        "type":"object",
        "properties":{
            "constant":{
                "type":"string",
                "const":"pakistan"
            }

        },
        "required":["constant"]

    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
        print("value",error.validator_value)
    assert len(errors)==1

#......................oneOf

def test_one_of():

    user = {
        "user_id": 25,
        "user_id":"ali"
    }

    schema = {
        "type": "object",
        "properties": {
            "user_id": {
                "oneOf": [
                    {"type": "integer"},
                    {"type": "string"}
                ]
            }
        },
        "required": ["user_id"]
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print("Field:", error.message)
        print("Rule:", error.validator)

    assert len(errors) == 0

#anyOf
def test_any_of():

    user = {
        "user_id": 25,
        
    }

    schema = {
        "type": "object",
        "properties": {
            "user_id": {
                "anyOf": [
                    {"type": "integer"},
                    {"type": "number"}
                ]
            }
        },
        "required": ["user_id"]
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print("Field:", error.message)
        print("Rule:", error.validator)

    assert len(errors) == 0
#.............allOf
def test_all_of():

    user = {
        "age": 19
    }

    schema = {
        "type": "object",
        "properties": {
            "age": {
                "allOf": [
                    {"type": "integer"},
                    {"minimum": 18},
                    {"maximum": 40}
                ]
            }
        }
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print(error.message)

    assert len(errors) == 0

#.................not
def test_not():
    user={
        "age":25
    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "not":{
                    "type":"string"
                }
            }
        },
        "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==1

#........................
def test_not1():
    user={
        "age":25
    }
    schema={
        "type":"object",
        "properties":{
            "age":{
                "allOf":[
                    {"type":"integer"}
                ],
                "not":{
                    "type":"string"
                }
            }
        },
        "required":["age"]
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0

#..............................if-then-else
def test_if_then_else():

    user = {
        "age": 20,
       # "adult_id": "A123",
        "guardian_name":"Ali"
    }

    schema = {
        "type": "object",
        "properties": {
            "age": {"type": "integer"},
            "adult_id": {"type": "string"},
            "guardian_name": {"type": "string"}
        },

        "if": {
            "properties": {
                "age": {"minimum": 18}
            },
            "required": ["age"]
        },

        "then": {
            "required": ["adult_id"]
        },

        "else": {
            "required": ["guardian_name"]
        }
    }

    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))

    for error in errors:
        print("Failed:", error.message)

    assert len(errors) == 1

#dependent required
def test_dependent():
    user={
        "name":"Ali",
        "email":"1234@gmail.com",
        #"phone": "03001234567"
    }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "email":{
                "type":"string"
            },
            
        },
        "dependencies":{
            "email":["phone"]
    }
    }
    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(user))
    
    for error in errors:
        print("Failed:", error.message)
    
        assert len(errors) == 1

#property..................

def test_property():
    user = {
    "user123": "Ali"
}
    schema={
        "type":"object",
        "propertyNames":{
            "pattern": "^[a-z0-9]+$"
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0                    
#....................
def test_property1():
    user = {
    "user_123": "Ali"
}
    schema={
        "type":"object",
        "propertyNames":{
            "pattern": "^[a-z0-9_]+$"
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0

#...................................patternProperry
def test_pattern_properties():
    user={
        "user_name":"Ali"
    }
    schema={
        "type":"object",
        "patternProperties":{
            "^user_":{
                 "type":"string"
            }
        }
       
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0

#...................................patternProperry
def test_pattern_properties1():
    user={
        "user_name":123
    }
    schema={
        "type":"object",
        "patternProperties":{
            "^user_":{
                 "type":"string"
            }
        }
       
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==1

#........................test additional properties
def test_additional_property():
    user={
        "user_name":"Ali",
        #"user_age":23,
        #"city":"Hasilpur"
        "email":"12@gmail.com"
    }
    schema={
        "type":"object",
        "patternProperties":{
            "^user_":{
                "type":"string"
            }
        },
        "additionalProperties":False
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
        print("valueerror",error.validator)
    assert len(errors)==1

#.......................
def test_additional_property1():
    user={
        "user_name":"Ali",
        #"user_age":23,
        "city":"Hasilpur",
        "email":"12@gmail.com"
    }
    schema={
        "type":"object",
        "patternProperties":{
            "^user_":{
                "type":"string"
            }
        },
        "properties":{
            "email":{
            "type":"string"
            }
        },
        "additionalProperties":False
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
        print("valueerror",error.validator)
    assert len(errors)==1

#.................................contain
def test_contain():
    user=[23,78,56]
    schema={
        "type":"array",
        
        "contains":{
            "type":"string"
        }
    }
    validator=Draft7Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==1

#.................................minContains
from jsonschema import Draft201909Validator
def test_min_contain():
    user=[12,"Ali",56,78,"asad"]
    schema={
        "type":"array",
        "contains":{
            "type":"string"
        },
        "minContains":2
    }
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==1
#.................................minContains
from jsonschema import Draft201909Validator
def test_min_contains():
    user=[12,"Ali",56,78,23,"asa","wed"]
    schema={
        "type":"array",
        "contains":{
            "type":"string"
        },
        "minContains":2
    }
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0

#.....................................maxcontain
def test_max_contain():
    user=[23,78,"ali"]
    schema={
        "type":"array",
        "contains":{
            "type":"string"
        },
        "maxContains":2
    }
        
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0

#..........................minmax

def test_both_contain():
    user=[23,78,"ali","asad","asa"]
    schema={
        "type":"array",
        "contains":{
            "type":"string"
        },
        "minContains":2,
        "maxContains":3
    }
        
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==0


#..........................unevaluated properties
def test_unevaluated():
    user={
      "name":"Ali",
      "age":56,
      #"city":"hsp"
}
    schema={
        "allOf":[
            {
            "properties":{
                "name":{
                    "type":"string"
                }
            }
        },
          {
              "properties":{
                  "age":{
                      "type":"integer"
                  }
              }
          }   
        
        ],
        "unevaluatedProperties": False
    }
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed ",error.message)
    assert len(errors)==0
   

#....................................functional dependency
def test_depedency(): 
    user={
        "name":"Ali",
        "email":"123@gmail.com",
       # "phone":"None"
   }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "email":{
                "type":"string"
            },
            "phone": {"type": "string"}
        },
        "dependentSchemas":{
            "email":{
                "required":["phone"]
            }
        }
    }
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("fsailed",error.message)
    assert len(errors)==1


def test_dependency(): 
    user={
        "name":"Ali",
        "email":"123@gmail.com",
        "phone":"None"
   }
    schema={
        "type":"object",
        "properties":{
            "name":{
                "type":"string"
            },
            "email":{
                "type":"string"
            },
            "phone": {"type": "string"}
        },
        "dependentSchemas":{
            "email":{
                "required":["phone"]
            }
        }
    }
    validator=Draft201909Validator(schema)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("fsailed",error.message)
    assert len(errors)==0

#............................ref test

def test_ref():

    users = {
        "user1": {
            "name": "Ali",
            "age": 22
        },
        "user2": {
            "name": "Sara",
            "age": 25
        }
    }

    schema = {
        "$defs": {
            "user": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"}
                },
                "required": ["name", "age"]
            }
        },

        "type": "object",
        "properties": {
            "user1": {"$ref": "#/$defs/user"},
            "user2": {"$ref": "#/$defs/user"}
        },
        "required": ["user1", "user2"]
    }

    validator = Draft201909Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Failed:", error.message)

    assert len(errors) == 0


def test_ref1():

    users = {
        "user1": {
            "name": "Ali",
            "age": "22"
        },
        "user2": {
            "name": "Sara",
            "age": 25
        }
    }

    schema = {
        "$defs": {
            "user": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"}
                },
                "required": ["name", "age"]
            }
        },

        "type": "object",
        "properties": {
            "user1": {"$ref": "#/$defs/user"},
            "user2": {"$ref": "#/$defs/user"}
        },
        "required": ["user1", "user2"]
    }

    validator = Draft201909Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Failed:", error.message)

    assert len(errors) == 1


#........................................arr ref
def test_ref_array():

    users = [
        {"name": "Ali", "age": 22},
        {"name": "Sara", "age": 25},
        {"name": "Ahmed", "age": "30"}
    ]

    schema = {
        "$defs": {
            "user": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"}
                },
                "required": ["name", "age"]
            }
        },

        "type": "array",
        "items": {
            "$ref": "#/$defs/user"
        }
    }

    validator = Draft201909Validator(schema)
    errors = list(validator.iter_errors(users))

    for error in errors:
        print("Failed:", error.message)

    assert len(errors) == 1

#....................................ref with email formate
def test_format_ref():
    user=[
        {"name":"Ali","email":"ali123@gmail.com"},
        {"name":"Fatima","email":"qwe123gmail.com"}
    ]
    schema={
        "$defs":{
            "user":{
                "type":"object",
                "properties":{
                      "name":{
                          "type":"string"
                      },
                      "email":{
                          "type":"string",
                          "format":"email"
                      }
                },
                "required":["name","email"]
            }
        },
        "type":"array",
        "items":{
            "$ref":"#/$defs/user"
        }
    }
    validator=Draft201909Validator(schema,format_checker=Draft201909Validator.FORMAT_CHECKER)
    errors=list(validator.iter_errors(user))
    for error in errors:
        print("failed",error.message)
    assert len(errors)==1

#.........................................default, examples, and title
def test_schema_metadata():

    user = {
        "name": "Ali"
    }

    schema = {
        "title": "User Information",
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "default": "Unknown",
                "examples": ["Ali", "Sara"]
            },
            "age": {
                "type": "integer",
                "default": 18
            }
        },
        "required":["name","age"]
    }

    validator = Draft201909Validator(schema)
    errors = list(validator.iter_errors(user))

    print("Schema title:", schema["title"])
    print("Errors:", len(errors))

    assert len(errors) == 1

#..................readonly
def test_read_write_only():

    response_data = {
        "id": 101,
        "name": "Ali",
        "password":"346789"
    }

    schema = {
        "type": "object",
        "properties": {
            "id": {
                "type": "integer",
                "readOnly": True
            },
            "name": {
                "type": "string"
            },
            "password": {
                "type": "string",
                "writeOnly": True
            }
        },
        "required": ["id", "name"]
    }

    validator = Draft201909Validator(schema)
    errors = list(validator.iter_errors(response_data))
    assert "id" in response_data
    assert "name" in response_data
    assert "password" in response_data

    for error in errors:
        print("Failed:", error.message)

    assert len(errors) == 0