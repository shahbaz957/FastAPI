from fastapi import FastAPI , Query
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
app = FastAPI()
# this app is our server variable like in node js we have const app = express()

app.middleware("http")(timing_middleware)

app.include_router(issues_router)
