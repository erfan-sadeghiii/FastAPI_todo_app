from fastapi import FastAPI, Depends, HTTPException, status, Response, Request,HTTPException 
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as starlette_HTTPException
from fastapi.exceptions import RequestValidationError
from tasks.routes import router as tasks_router
from users.routes import router as users_router
from contextlib import asynccontextmanager
from users.models import UserModel
from sqlalchemy.orm import Session
from core.database import get_db
from users.models import UserModel, Token
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import (
    HTTPBasic,
    HTTPBasicCredentials,
    APIKeyHeader,
    APIKeyQuery,
    HTTPAuthorizationCredentials,
    HTTPBearer,
)
from auth.basic_auth import get_current_username
import time

security = HTTPBasic()


@asynccontextmanager
async def life_span(app: FastAPI):
    print("s")
    yield
    print("e")


# app = FastAPI(lifespan=life_span,openapi_tags=tags_metdata)
app = FastAPI(
    title="Simple Todo App Api",
    description="this is a simple blog app with minimal usage of authentication and post managing",
    version="0.0.1",
    terms_of_service="http://example.com/terms/",
    contact={
        "name": "erfan sadeghi ",
        "url": "https://erfan.ir/",
        "email": "bigdeli.ali3@gmail.com",
    },
    license_info={"name": "MIT"},
    # docs_url="/swagger",
)


@app.get("/")
def home():
    return "hello"


app.include_router(tasks_router)
app.include_router(users_router)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)  # letting it go throw

    process_time = time.perf_counter() - start_time
    response.headers["X-process-Time"] = str(process_time)

    return response


@app.get("/pulbic")
def pulbic():
    return "public !!!!"


@app.get("/private")
def private(user: UserModel = Depends(get_current_username)):
    # def private(credentials: HTTPBasicCredentials = Depends(security)):
    # print(credentials)
    print(user)
    return "private !!!!"


header_schema = APIKeyHeader(name="x-key")
# header_schema = APIKeyQuery(name="x-key")


@app.get("/api-key-private")
def api_key_private(api_key=Depends(header_schema)):

    print(api_key)
    return "api key private !!!!"


htttp_bearer = HTTPBearer(scheme_name="Token")


@app.get("/bear-private")
def http_bearer_private(
    credentials: HTTPAuthorizationCredentials = Depends(htttp_bearer),
    db: Session = Depends(get_db),
):

    # print(credentials)
    # return "api key private !!!!"
    token_obj = db.query(Token).filter_by(token=credentials.credentials).one_or_none()
    if not token_obj:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="credentials not provided"
        )

    return token_obj.user


@app.post("/set-cookie")
def set_cookie(response: Response):
    response.set_cookie(key="message", value="hello world")
    return {"message": "cookie has been setted"}


@app.get("/get-cookie")
def set_cookie(request: Request):
    print(request.cookies)
    return {"message": request.cookies}


origins = ["http://127.0.0.1:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(starlette_HTTPException)
async def http_exception_handler(request,exc):
    error_response ={
        "error" :True,
        "status_code": exc.status_code,
        "msg" : str(exc.detail)
    }

    return JSONResponse(status_code=exc.status_code,content=error_response)



@app.exception_handler(RequestValidationError)
async def http_exception_handler(request,exc):
    error_response ={
        "error" :True,
        "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
        "msg" : "there sa a fucking problem"
    }

    return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,content=error_response)




