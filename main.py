from fastapi import FastAPI

app = FastAPI(title='GYM Membership Management API')

@app.get("/")
def home():
    return {"message":"Welcome to Gym Membership Management"}

#Members Database
members = [

    {
        "id":1,
        "name":"John",
        "membership_days":30
    },

    {
        "id":2,
        "name":"David",
        "membership_days":45
    },

    {
        "id":3,
        "name":"Emma",
        "membership_days":20
    },

    {
        "id":4,
        "name":"Olivia",
        "membership_days":60
    },

    {
        "id":5,
        "name":"James",
        "membership_days":15
    }

]


#Get All Members
@app.get("/members")
def get_members():
    return members

#Get Member by ID
@app.get("/members/{member_id}")
def get_member(member_id:int):

    for member in members:

        if member["id"] == member_id:
            return member

    return {"message":"Member not found"}



from pydantic import BaseModel

renew_requests = []

class MembershipRenew(BaseModel):

    member_id:int
    days:int


    #Apply Membership Renewal
@app.post("/renew-membership")
def renew_membership(request:MembershipRenew):

    renew_requests.append({

        "member_id":request.member_id,
        "days":request.days,
        "status":"Pending"

    })

    return {"message":"Renewal Request Pending"}

class Member(BaseModel):
    id: int
    name: str
    membership_days: int

#Add New Gym Member
@app.post("/members/add")
def add_member(member: Member):

    # Check if member ID already exists
    for m in members:
        if m["id"] == member.id:
            return {
                "message": "Member ID already exists"
            }

    members.append(member.dict())

    return {
        "message": "New Gym Member Added Successfully",
        "member": member
    }

#Delete Existing Gym Member
@app.delete("/members/delete/{member_id}")
def delete_member(member_id: int):

    for member in members:

        if member["id"] == member_id:

            members.remove(member)

            return {
                "message": "Member Removed Successfully",
                "removed_member": member
            }

    return {
        "message": "Member Not Found"
    }


#Get Renewal Requests
@app.get("/renew-requests")
def get_requests():
    return renew_requests

#Approve Membership Renewal
@app.put("/approve-renewal/{member_id}")
def approve_renewal(member_id:int):

    # Search Renewal Request

    for request in renew_requests:

        if request["member_id"] == member_id and request["status"] == "Pending":

            # Search Member

            for member in members:

                if member["id"] == member_id:

                    member["membership_days"] += request["days"]

                    request["status"] = "Approved"

                    return {

                        "message":"Membership Renewed Successfully",

                        "member":member,

                        "renew_request":request

                    }

    return {

        "message":"Pending Renewal Request Not Found"

    }


