from fastapi import FastAPI
from web.task import router, register_router, token_router,ping_router
from exceptions import Missing, Duplicate, Wrong_Entry
from fastapi.responses import JSONResponse
from fastapi import Request
import logging
from config import settings
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(register_router)
app.include_router(token_router)
app.include_router(ping_router)

@app.exception_handler(Missing)
async def missin_exception(request:Request, exception):
    return JSONResponse(status_code=404, content={"message":str(exception)})

@app.exception_handler(Duplicate)
async def duplicate_exception(request:Request, exception):
    return JSONResponse(status_code=409, content={"message":str(exception)})

@app.exception_handler(Wrong_Entry)
async def wrong_entry_exception(request:Request, exception):
    return JSONResponse(status_code=401, content={"message":str(exception)},headers={"WWW-Authenticate":"Bearer"})


@app.exception_handler(Exception)
async def other_exceptions(request:Request, exception):
    logging.exception(exception)
    return JSONResponse(status_code=500, content={"message":"unexpected error"})
