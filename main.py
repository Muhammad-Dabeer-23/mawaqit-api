from fastapi import FastAPI
from controllers.mawaqitController import router as mawaqitRouter

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

def create_app() -> FastAPI:
    app = FastAPI(title='Mawaqit Api', debug=False, read_root="/")
    return app

app = create_app()
app.include_router(router=mawaqitRouter)