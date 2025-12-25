from fastapi import FastAPI

from app.api.endpoints.v1 import router
from app.common.api_exceptions import RequestErrorHandler, RequestError
from app.core.db.db_session import engine
from app.database.postgres.model import model
from app.middleware.request_middleware import RequestContextLogMiddleware


app = FastAPI()

model.metadata.create_all(bind=engine)
app.include_router(router.api_router, prefix='/v1')
app.add_middleware(RequestContextLogMiddleware)

@app.get("/")
async def root():
    return {"Hello World"}

@app.exception_handler(RequestError)
async def request_error_internal(request, exc):
    reh = RequestErrorHandler(exc=exc)
    return reh.process_message()