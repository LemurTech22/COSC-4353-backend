from fastapi import APIRouter, Depends
from .routes import events, profile, volunteer_matching, volunteer_history, notifications
from .auth import AuthProvider

# create main v1 router
api_router = APIRouter(prefix="/v1")

auth = AuthProvider(
    domain="dev-7cil5in0armf7kxj.us.auth0.com",
    audience="https://COSC-4353-Volunteer-App",
    algorithms=["RS256"]
)

# include individual routers
api_router.include_router(events.router)
api_router.include_router(profile.router)
api_router.include_router(volunteer_matching.router)
api_router.include_router(volunteer_history.router)
api_router.include_router(notifications.router)


@api_router.get("/protected")
async def protected_route(payload=Depends(auth.verify_jwt)):
    return {"message": "Protected data", "user": payload}