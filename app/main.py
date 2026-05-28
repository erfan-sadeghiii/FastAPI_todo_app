from fastapi import FastAPI
from tasks.routes import router as tasks_router
from users.routes import router as users_router
from contextlib import asynccontextmanager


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


