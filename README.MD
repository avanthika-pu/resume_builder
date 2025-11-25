#Online Resume Builder

Creation of online resume builder with django rest api

-->Designing and implementing the database models for users, resumes, and related sections education, experience, skills.
--> Framework : Django REST Framework
--> Database : sqlite3


Implemented the User management with JWT Authentication.
User Management -> Register User
                -> Login User(will get the Refresh token and access token)


Resume Management:
1. Add resume , Get Resume (by id)
2. Add education details in to resume, Get education details by id and normal way.
3. Add experience details in to resume , Getting the details also by id.
4. Add Skills to resume based on the proficiency's. Get detailed skills including resume by id.


Implemented sections:

/api/register/ - POST - JWT Token Generetion.

/api/login/ -POST - JWT Token(Access and refresh token)

/api/resumes/ - GET, POST - listing and creating resumes. - Auth included

/api/resumes/{id}/  - GET, PUT, DELETE - Retrieve, update, delete a resume -Auth included

/api/resumes/{id}/education/ - GET, POST - Auth included

/api/resumes/{id}/experience/ - GET, POST - Auth included

/api/resumes/{id}/skills/ - GET, POST -Auth included

--> Swagger implementation for the best documentation has been implemented.



