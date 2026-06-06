from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    status,
    Response,
    Request,
    HTTPException,
)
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
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.jobstores.redis import RedisJobStore
import httpx
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

jobStores = {
    "default":RedisJobStore(jobs_key="apscheduler.jobs", run_times_key="apscheduler.run_times",host="redis",port=6379,db=1)
}

# scheduler = AsyncIOScheduler()
scheduler = AsyncIOScheduler(jobstores=jobStores)

from core.config import Setting
def my_task():
    # print(f"Task executed at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info(f"Task executed at {time.strftime('%Y-%m-%d %H:%M:%S')}")

security = HTTPBasic()


@asynccontextmanager
async def life_span(app: FastAPI):
    print("s")
    scheduler.add_job(my_task,IntervalTrigger(seconds=10),id="my_task",replace_existing=True)
    scheduler.start()
    print("scheduler start")
    yield
    scheduler.shutdown()
    print("scheduler end")
    print("e")


# app = FastAPI(lifespan=life_span,openapi_tags=tags_metdata)
app = FastAPI(
    lifespan=life_span,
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
def get_cookie(request: Request):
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
async def http_exception_handler(request, exc):
    error_response = {
        "error": True,
        "status_code": exc.status_code,
        "msg": str(exc.detail),
    }

    return JSONResponse(status_code=exc.status_code, content=error_response)


@app.exception_handler(RequestValidationError)
async def http_exception_handler_2(request, exc):
    error_response = {
        "error": True,
        "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
        "msg": "there is a fucking problem",
    }

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, content=error_response
    )


from fastapi import BackgroundTasks

import random

task_counter =1

def start_task(task_id):
    print("task has started",task_id)
    print("doing the process",task_id)
    time.sleep(random.randint(3,10))
    print("finished task",task_id)



@app.get("/initialize-a-background-task",status_code=200)
async def initial_task(background_tasks:BackgroundTasks):
    global task_counter
    background_tasks.add_task(start_task,task_id=task_counter)
    task_counter+=1
    return JSONResponse(content={"detail":"wait !"})

from  core.celery_conf import add_number
from celery.result import AsyncResult

@app.get("/initialize-celery-task",status_code=200)
async def initial_celery_task():
    # add_number.delay(1,2)
    return JSONResponse(content={"detail":add_number.delay(1,2).id})


@app.get("/check-celery-task-result",status_code=200)
async def check_task(task_id:str):
    # add_number.delay(1,2)
    result = AsyncResult(task_id).ready()
    return JSONResponse(content={"result":result})


from fastapi_cache import FastAPICache
# from fastapi_cache.backends.inmemory import InMemoryBackend
from fastapi_cache.backends.redis import RedisBackend
from fastapi_cache.decorator import cache

from redis import asyncio as aioredis

# cache_backend = InMemoryBackend()
redis = aioredis.from_url(Setting.REDIS_URL)
cache_backend = RedisBackend(redis,)
FastAPICache.init(cache_backend,prefix="fastapi-cache")

async def request_current_weather(latitude:float , longitude:float):
    url = "https://api.open-meteo.com/v1/forecast"
    params ={
        "latitude":latitude,
        "longitude":longitude,
        "current_weather": True,
    }

    async with httpx.AsyncClient() as client :
        response = await client.get(url,params= params)

    if response.status_code == 200:
        data = response.json()
        current_weather = data.get("current_weather",{})
        return current_weather
    else:
        return None

@app.get("/fetch-current-weather",status_code=200)
@cache(expire=10)
async def fetch_current_weather(latitude:float = 40.7128,longitude:float=-74.0060):
    # cache_key = f"weather-{latitude}-{longitude}"
    
    # cached_data = await cache_backend.get(cache_key)
    # if cached_data:
    #     return JSONResponse(content={"current_weather":cached_data})
    

    current_weather = await request_current_weather(latitude,longitude)

    if current_weather:
        # cache_backend.set(cache_key,currrent_weather,10)
        # await cache_backend.set(cache_key, current_weather, 10)  # Added await
        return JSONResponse(content={"current_weather":current_weather})
    else:
        return JSONResponse(content={"detail":"Failed to fetch weather"},status_code=500)

from core.email_util import send_mail

@app.get("/send-mail",status_code=200)
async def test_send_mail():
    await send_mail(
        subject="Test Email from FastAPI",
        recipients=["ernstosadeghi@gmail.com"],
        body ="This is a test emailsent using the fastapi mail"
    ) 

    return JSONResponse(content={"detail":"mail has been sent"})
